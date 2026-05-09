from sqlalchemy.orm import Session
from sqlalchemy import select
from .base import NormalizedArticle, normalize_name
from ...models import Outlet, Reporter, Article


def get_or_create_outlet(db: Session, name: str | None, domain: str | None) -> Outlet:
    stmt = select(Outlet).where(Outlet.domain == domain) if domain else select(Outlet).where(Outlet.name == (name or "Unknown Outlet"))
    outlet = db.execute(stmt).scalar_one_or_none()
    if outlet: return outlet
    outlet = Outlet(name=name or domain or "Unknown Outlet", domain=domain, category=None, geography=None)
    db.add(outlet); db.flush(); return outlet


def get_or_create_reporter(db: Session, author: str | None, outlet: Outlet) -> Reporter | None:
    if not author: return None
    norm = normalize_name(author)
    reporter = db.execute(select(Reporter).where(Reporter.normalized_name == norm, Reporter.outlet_id == outlet.id)).scalar_one_or_none()
    if reporter: return reporter
    reporter = Reporter(name=author.strip(), normalized_name=norm, outlet_id=outlet.id, bio=None, beats=None, email=None, social_urls=None)
    db.add(reporter); db.flush(); return reporter


def upsert_articles(db: Session, records: list[NormalizedArticle]) -> tuple[int, int]:
    created = skipped = 0
    for rec in records:
        if db.execute(select(Article).where(Article.canonical_url == rec.canonical_url)).scalar_one_or_none():
            skipped += 1; continue
        outlet = get_or_create_outlet(db, rec.outlet or rec.domain, rec.domain)
        reporter = get_or_create_reporter(db, rec.author, outlet)
        article = Article(title=rec.title, url=rec.url, canonical_url=rec.canonical_url, outlet_id=outlet.id, reporter_id=reporter.id if reporter else None, author_raw=rec.author, published_at=rec.published_at, body_text=rec.body, summary=rec.summary, source_provider=rec.source_provider, language=rec.language)
        db.add(article); created += 1
    db.commit()
    return created, skipped
