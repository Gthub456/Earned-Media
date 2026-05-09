from io import StringIO
from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session
from sqlalchemy import select
from ..database import get_db
from ..models import Article
from ..schemas import ArticleRead, ArticleSearchRequest
from ..services.ingestion.csv_import import parse_csv
from ..services.ingestion.repository import upsert_articles
from ..services.ingestion.gdelt import GDELTAdapter
from ..services.ingestion.newsapi import NewsAPIAdapter
from ..services.ingestion.rss import RSSAdapter
router=APIRouter(prefix="/articles", tags=["articles"])
@router.post("/import/csv")
async def import_csv(file: UploadFile=File(...), db: Session=Depends(get_db)):
    text=(await file.read()).decode("utf-8-sig")
    created, skipped=upsert_articles(db, parse_csv(StringIO(text)))
    return {"created": created, "skipped_duplicates": skipped}
@router.post("/search")
def search_articles(payload: ArticleSearchRequest, db: Session=Depends(get_db)):
    if payload.provider=="gdelt": records=GDELTAdapter().search(payload.query or "", payload.date_from, payload.date_to, payload.limit)
    elif payload.provider=="newsapi": records=NewsAPIAdapter().search(payload.query or "", payload.date_from, payload.date_to, payload.limit)
    else: records=RSSAdapter().fetch(payload.feed_urls, payload.limit)
    created, skipped=upsert_articles(db, records)
    return {"provider": payload.provider, "fetched": len(records), "created": created, "skipped_duplicates": skipped}
@router.get("", response_model=list[ArticleRead])
def list_articles(db: Session=Depends(get_db)): return db.execute(select(Article).order_by(Article.published_at.desc().nullslast())).scalars().all()
@router.get("/{article_id}", response_model=ArticleRead)
def get_article(article_id:int, db: Session=Depends(get_db)):
    obj=db.get(Article, article_id)
    if not obj: raise HTTPException(404,"Article not found")
    return obj
