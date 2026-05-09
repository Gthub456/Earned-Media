from datetime import date
import logging, requests
from dateutil.parser import parse
from ...config import get_settings
from .base import NormalizedArticle
log = logging.getLogger(__name__)

class NewsAPIAdapter:
    endpoint = "https://newsapi.org/v2/everything"
    def search(self, query: str, date_from: date | None = None, date_to: date | None = None, limit: int = 25) -> list[NormalizedArticle]:
        key = get_settings().news_api_key
        if not key:
            log.info("NEWS_API_KEY missing; NewsAPI disabled")
            return []
        params = {"q": query, "apiKey": key, "pageSize": min(limit, 100), "sortBy": "relevancy", "language": "en"}
        if date_from: params["from"] = date_from.isoformat()
        if date_to: params["to"] = date_to.isoformat()
        try:
            r = requests.get(self.endpoint, params=params, timeout=15); r.raise_for_status(); rows = r.json().get("articles", [])
        except Exception as exc:
            log.warning("NewsAPI search failed: %s", exc); return []
        out=[]
        for a in rows:
            try: dt = parse(a.get("publishedAt")) if a.get("publishedAt") else None
            except Exception: dt = None
            out.append(NormalizedArticle(title=a.get("title") or "Untitled", url=a.get("url") or "", outlet=(a.get("source") or {}).get("name"), author=a.get("author"), published_at=dt, summary=a.get("description"), body=a.get("content"), source_provider="newsapi"))
        return [a for a in out if a.url]
