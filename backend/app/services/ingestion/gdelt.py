from datetime import date
import logging, time, requests
from .base import NormalizedArticle

log = logging.getLogger(__name__)

class GDELTAdapter:
    endpoint = "https://api.gdeltproject.org/api/v2/doc/doc"
    def search(self, query: str, date_from: date | None = None, date_to: date | None = None, limit: int = 25) -> list[NormalizedArticle]:
        params = {"query": query, "mode": "ArtList", "format": "json", "maxrecords": min(limit, 250), "sort": "HybridRel"}
        if date_from: params["startdatetime"] = date_from.strftime("%Y%m%d000000")
        if date_to: params["enddatetime"] = date_to.strftime("%Y%m%d235959")
        try:
            time.sleep(0.2)
            r = requests.get(self.endpoint, params=params, timeout=15)
            r.raise_for_status()
            data = r.json().get("articles", [])
        except Exception as exc:
            log.warning("GDELT search failed: %s", exc)
            return []
        return [NormalizedArticle(title=a.get("title") or "Untitled", url=a.get("url") or "", outlet=a.get("domain"), author=None, published_at=None, summary=a.get("seendate"), source_provider="gdelt") for a in data if a.get("url")]
