import json
from sqlalchemy.orm import Session
from sqlalchemy import select
from ..scoring.relevance import score_relevance
from ..scoring.confidence import confidence_score
from .templates import build_pitch_card
from ...models import CampaignBrief, Client, Reporter, ReporterProfile, Article, PitchRecommendation

def generate_recommendations(db: Session, campaign_brief_id: int, reporter_ids: list[int] | None = None) -> list[PitchRecommendation]:
    campaign = db.get(CampaignBrief, campaign_brief_id)
    if not campaign: raise ValueError("Campaign brief not found")
    client = db.get(Client, campaign.client_id)
    q = select(ReporterProfile).order_by(ReporterProfile.created_at.desc())
    profiles = db.execute(q).scalars().all()
    seen=set(); recs=[]
    for profile in profiles:
        if profile.reporter_id in seen: continue
        seen.add(profile.reporter_id)
        if reporter_ids and profile.reporter_id not in reporter_ids: continue
        reporter = db.get(Reporter, profile.reporter_id)
        articles = db.execute(select(Article).where(Article.reporter_id == profile.reporter_id).order_by(Article.published_at.desc().nullslast())).scalars().all()
        score, breakdown = score_relevance(client, campaign, profile, reporter)
        conf = confidence_score(profile, articles)
        card = build_pitch_card(client, campaign, reporter, profile, articles, score, conf, breakdown)
        rec = PitchRecommendation(client_id=client.id, campaign_brief_id=campaign.id, reporter_id=reporter.id, relevance_score=score, confidence_score=conf, score_breakdown_json=json.dumps({"breakdown": breakdown, "pitch_card": card}), recommended_angle=card["recommended_client_positioning"], recommended_pitch_archetype=card["recommended_pitch_archetype"], evidence_to_provide=card["evidence_assets_needed"], avoid_these_angles=card["angles_to_avoid"], suggested_subject_lines_json=json.dumps(card["suggested_subject_lines"]), rationale=card["why_this_reporter_fits"])
        db.add(rec); recs.append(rec)
    db.commit()
    for r in recs: db.refresh(r)
    return sorted(recs, key=lambda r: r.relevance_score, reverse=True)
