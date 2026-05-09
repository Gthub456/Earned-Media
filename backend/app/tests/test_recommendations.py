import json
from app.models import Client, CampaignBrief, Reporter, ReporterProfile, Outlet, Article
from app.services.recommendations.templates import build_pitch_card

def test_pitch_card_contains_caveat_and_subjects():
    client=Client(id=1, name="Acme", industry="AI", target_audience="CIOs", excluded_topics="spam")
    camp=CampaignBrief(id=1, client_id=1, name="Camp", topic_keywords="AI benchmarks")
    outlet=Outlet(name="Tech News", domain="tech.example")
    rep=Reporter(name="Jane Doe", normalized_name="jane doe", outlet=outlet)
    profile=ReporterProfile(reporter_id=1, themes_json='[{"theme":"proprietary data/report","count":1}]', top_sources_json='[]', pitch_archetypes_json=json.dumps(["Proprietary data + trend"]), article_count=1, profile_summary="Covers benchmarks")
    card=build_pitch_card(client,camp,rep,profile,[Article(title="A",url="https://x",canonical_url="https://x")],50,60,{})
    assert len(card["suggested_subject_lines"]) == 3
    assert "not a guaranteed coverage prediction" in card["caveat"]
