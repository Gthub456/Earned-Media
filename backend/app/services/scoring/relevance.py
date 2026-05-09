import json, re
from ...models import Client, CampaignBrief, ReporterProfile, Reporter

def terms(text: str | None) -> set[str]:
    return {w.lower() for w in re.findall(r"[A-Za-z][A-Za-z0-9\-]{2,}", text or "")}

def jaccard(a: set[str], b: set[str]) -> float:
    return len(a & b) / len(a | b) if a and b else 0.0

def score_relevance(client: Client, campaign: CampaignBrief, profile: ReporterProfile, reporter: Reporter | None = None) -> tuple[float, dict]:
    keywords = json.loads(profile.top_keywords_json or "[]")
    themes = json.loads(profile.themes_json or "[]")
    kw_text = " ".join(k.get("term", "") for k in keywords) + " " + " ".join(t.get("theme", "") for t in themes)
    campaign_terms = terms(" ".join([campaign.topic_keywords or "", campaign.objective or "", client.industry or "", client.key_messages or ""]))
    profile_terms = terms(kw_text)
    topic = jaccard(campaign_terms, profile_terms)
    recent = min(1.0, profile.article_count / 5)
    freq = min(1.0, profile.article_count / 10)
    source_fit = 0.8 if any(s in (profile.top_sources_json or "").lower() for s in ["founder", "analyst", "customer"]) else 0.35
    competitor = 1.0 if terms(client.competitors) & profile_terms or terms(campaign.competitors) & profile_terms else 0.25
    outlet_fit = 0.6
    if reporter and reporter.outlet and campaign.target_outlets:
        outlet_fit = 1.0 if reporter.outlet.name.lower() in campaign.target_outlets.lower() or (reporter.outlet.domain or "").lower() in campaign.target_outlets.lower() else 0.35
    novelty = max(0.2, 1.0 - competitor)
    exclusion = 1.0 if terms(client.excluded_topics) & profile_terms else 0.0
    weighted = {"topic_similarity": topic*30, "recent_coverage": recent*15, "frequency": freq*15, "source_fit": source_fit*10, "competitor_adjacent_coverage": competitor*10, "outlet_audience_fit": outlet_fit*10, "novelty_white_space": novelty*5, "exclusion_conflict_penalty": -exclusion*5}
    total = max(0.0, min(100.0, sum(weighted.values())))
    return round(total, 2), {k: round(v, 2) for k, v in weighted.items()}
