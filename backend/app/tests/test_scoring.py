from app.models import Client, CampaignBrief, ReporterProfile
from app.services.scoring.relevance import score_relevance

def test_relevance_score_has_breakdown():
    c=Client(name="Acme", industry="AI automation", key_messages="customer support", competitors="RivalCo", excluded_topics="crypto")
    camp=CampaignBrief(client_id=1, name="Campaign", topic_keywords="AI automation benchmark", objective="win thought leadership")
    p=ReporterProfile(reporter_id=1, top_keywords_json='[{"term":"ai","count":3},{"term":"automation","count":2}]', themes_json='[{"theme":"proprietary data/report","count":1}]', top_sources_json='[{"source_type":"analyst","count":1}]', article_count=4)
    score, breakdown = score_relevance(c, camp, p)
    assert score > 0
    assert "topic_similarity" in breakdown
