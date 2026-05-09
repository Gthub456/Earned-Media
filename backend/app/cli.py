import argparse
from pathlib import Path
from io import StringIO
from .database import init_db, SessionLocal
from .models import Client, CampaignBrief
from .services.ingestion.csv_import import parse_csv
from .services.ingestion.repository import upsert_articles
from .services.analysis import run_analysis
from .services.recommendations.generator import generate_recommendations


def seed() -> None:
    init_db(); db=SessionLocal()
    try:
        client = db.query(Client).filter_by(name="NimbusData Labs").first()
        if not client:
            client=Client(name="NimbusData Labs", description="B2B AI platform for customer support analytics.", website="https://example.com", industry="AI customer support automation", target_audience="operations, customer experience, and technology leaders", key_messages="measurable service gains, transparent AI, practical automation", competitors="Zendesk, Intercom, ServiceNow", excluded_topics="job replacement hype")
            db.add(client); db.commit(); db.refresh(client)
        if not db.query(CampaignBrief).filter_by(name="Practical AI Proof Campaign").first():
            db.add(CampaignBrief(client_id=client.id, name="Practical AI Proof Campaign", objective="Position NimbusData as an evidence-backed expert on practical AI automation.", topic_keywords="AI, automation, customer support, benchmark, transparency", competitors="Zendesk, Intercom, ServiceNow", target_outlets="Tech Ledger, Brand Journal, Startup Market Review", target_geographies="United States")); db.commit()
    finally: db.close()

def ingest_demo() -> None:
    seed(); db=SessionLocal(); text=Path("examples/demo_articles.csv").read_text(); print(upsert_articles(db, parse_csv(StringIO(text)))); db.close()

def analyze() -> None:
    init_db(); db=SessionLocal(); print(run_analysis(db)); db.close()

def recommend() -> None:
    init_db(); db=SessionLocal(); campaign=db.query(CampaignBrief).first(); print([r.id for r in generate_recommendations(db, campaign.id)] if campaign else "No campaign"); db.close()

if __name__ == "__main__":
    p=argparse.ArgumentParser(); p.add_argument("command", choices=["seed","ingest-demo","analyze","recommend"]); args=p.parse_args()
    {"seed": seed, "ingest-demo": ingest_demo, "analyze": analyze, "recommend": recommend}[args.command]()
