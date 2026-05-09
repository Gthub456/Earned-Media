import json
from ...models import Client, CampaignBrief, Reporter, ReporterProfile, Article
CAVEAT = "This is a strategic fit score, not a guaranteed coverage prediction; use human judgment and avoid automated spam outreach."

def build_pitch_card(client: Client, campaign: CampaignBrief, reporter: Reporter, profile: ReporterProfile, articles: list[Article], score: float, confidence: float, breakdown: dict) -> dict:
    themes = json.loads(profile.themes_json or "[]")
    sources = json.loads(profile.top_sources_json or "[]")
    archetypes = json.loads(profile.pitch_archetypes_json or "[]") or ["Proprietary data + trend"]
    primary = archetypes[0]
    topic = (campaign.topic_keywords or client.industry or "the topic").split(",")[0]
    recent = [{"title": a.title, "url": a.url, "published_at": a.published_at.isoformat() if a.published_at else None} for a in articles[:5]]
    subject_lines = [f"Data-backed angle on {topic} for {reporter.name}", f"Expert context: {topic} trend affecting {client.target_audience or 'your readers'}", f"Story idea: {client.name} perspective on {topic}"]
    angle = f"Position {client.name} around a {primary.lower()} angle tied to {topic}, grounded in evidence the reporter can verify."
    return {"reporter_name": reporter.name, "outlet": reporter.outlet.name if reporter.outlet else None, "relevance_score": score, "confidence_score": confidence, "why_this_reporter_fits": profile.profile_summary, "recent_article_examples": recent, "common_themes": themes, "common_sources": sources, "recommended_pitch_archetype": primary, "recommended_client_positioning": angle, "evidence_assets_needed": "Provide proprietary data, named expert availability, customer proof points, and links to verifiable background materials.", "angles_to_avoid": f"Avoid topics excluded by the client brief ({client.excluded_topics or 'none listed'}), unsupported claims, fake personalization, and broad product announcements without news value.", "suggested_subject_lines": subject_lines, "draft_pitch_paragraph": f"Hi {reporter.name}, based on your recent coverage themes, {client.name} can offer a concise, evidence-backed perspective on {topic}. The strongest fit appears to be a {primary.lower()} with verifiable data and a human source available for follow-up. {CAVEAT}", "caveat": CAVEAT, "score_breakdown": breakdown}
