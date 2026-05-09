from collections import Counter
from datetime import date, timedelta
import json
from sqlalchemy.orm import Session
from sqlalchemy import select
from .nlp.cleaner import clean_text
from .nlp.keywords import extract_keywords
from .nlp.entities import extract_entities
from .nlp.themes import detect_themes
from .nlp.quotes import extract_quoted_sources
from .nlp.embeddings import EmbeddingProvider
from .scoring.archetypes import recommend_archetypes
from ..models import Article, ArticleAnalysis, Reporter, ReporterProfile

STATUS = {"last_run": None, "articles_analyzed": 0, "profiles_generated": 0, "message": "Not run yet"}

def analyze_article(article: Article) -> ArticleAnalysis:
    text = clean_text(" ".join([article.title or "", article.summary or "", article.body_text or ""]))
    embed_id, _ = EmbeddingProvider().embed(text)
    return ArticleAnalysis(article_id=article.id, entities_json=json.dumps(extract_entities(text)), keywords_json=json.dumps(extract_keywords(text)), themes_json=json.dumps(detect_themes(text)), quoted_sources_json=json.dumps(extract_quoted_sources(text)), embedding_id=embed_id)

def run_analysis(db: Session, reporter_id: int | None = None) -> dict:
    q = select(Article).outerjoin(ArticleAnalysis).where(ArticleAnalysis.id.is_(None))
    if reporter_id: q = q.where(Article.reporter_id == reporter_id)
    count=0
    for article in db.execute(q).scalars().all():
        db.add(analyze_article(article)); count += 1
    db.commit()
    prof_count = generate_reporter_profiles(db, reporter_id)
    STATUS.update({"articles_analyzed": count, "profiles_generated": prof_count, "message": "Analysis complete"})
    return STATUS

def _counter_from_json(rows: list[str | None], field: str) -> Counter:
    c=Counter()
    for raw in rows:
        for item in json.loads(raw or "[]"):
            if isinstance(item, dict): c[item.get(field) or item.get("term") or item.get("theme") or item.get("source_type")] += item.get("count", 1)
            elif item: c[str(item)] += 1
    c.pop(None, None); return c

def generate_reporter_profiles(db: Session, reporter_id: int | None = None) -> int:
    reporters = db.execute(select(Reporter).where(Reporter.id == reporter_id) if reporter_id else select(Reporter)).scalars().all()
    generated=0
    end = date.today(); start = end - timedelta(days=365)
    for rep in reporters:
        articles = db.execute(select(Article).where(Article.reporter_id == rep.id)).scalars().all()
        if not articles: continue
        analyses = [a.analysis for a in articles if a.analysis]
        kw = _counter_from_json([a.keywords_json for a in analyses], "term").most_common(20)
        ent=Counter(); themes=Counter(); sources=Counter()
        for an in analyses:
            ents=json.loads(an.entities_json or "{}")
            for vals in ents.values(): ent.update(vals)
            for t in json.loads(an.themes_json or "[]"): themes[t.get("theme")] += 1
            for s in json.loads(an.quoted_sources_json or "[]"): sources[s.get("source_type", "unknown")] += 1
        theme_list=[{"theme": k, "count": v} for k,v in themes.most_common(10) if k]
        arch = recommend_archetypes(theme_list)
        summary = f"{rep.name} has {len(articles)} stored article(s). Common themes include {', '.join([t['theme'] for t in theme_list[:3]]) or 'general industry coverage'}. Use body-backed analysis when available; snippet-only records are lower confidence."
        profile = ReporterProfile(reporter_id=rep.id, date_range_start=start, date_range_end=end, top_keywords_json=json.dumps([{"term": k, "count": v} for k,v in kw]), top_entities_json=json.dumps([{"entity": k, "count": v} for k,v in ent.most_common(20)]), top_sources_json=json.dumps([{"source_type": k, "count": v} for k,v in sources.most_common(10)]), themes_json=json.dumps(theme_list), pitch_archetypes_json=json.dumps(arch), article_count=len(articles), profile_summary=summary)
        db.add(profile); generated += 1
    db.commit(); return generated
