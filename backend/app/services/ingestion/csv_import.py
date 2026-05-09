import csv
from datetime import datetime
from io import TextIOBase, StringIO
from dateutil.parser import parse
from .base import NormalizedArticle


def _parse_date(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        return parse(value)
    except Exception:
        return None


def parse_csv(file_obj: TextIOBase | StringIO) -> list[NormalizedArticle]:
    reader = csv.DictReader(file_obj)
    articles: list[NormalizedArticle] = []
    for row in reader:
        title = (row.get("title") or row.get("headline") or "").strip()
        url = (row.get("url") or row.get("link") or "").strip()
        if not title or not url:
            continue
        articles.append(NormalizedArticle(
            title=title,
            url=url,
            outlet=(row.get("outlet") or row.get("source") or row.get("publication") or "").strip() or None,
            author=(row.get("author") or row.get("byline") or "").strip() or None,
            published_at=_parse_date(row.get("published_at") or row.get("date") or row.get("published")),
            body=(row.get("body") or row.get("body_text") or row.get("content") or "").strip() or None,
            summary=(row.get("summary") or row.get("snippet") or "").strip() or None,
            keywords=(row.get("keywords") or "").strip() or None,
            source_provider="csv",
        ))
    return articles
