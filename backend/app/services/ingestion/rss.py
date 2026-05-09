from dateutil.parser import parse
import feedparser
from .base import NormalizedArticle

class RSSAdapter:
    def fetch(self, feed_urls: list[str], limit: int = 50) -> list[NormalizedArticle]:
        articles=[]
        for feed_url in feed_urls:
            feed = feedparser.parse(feed_url)
            outlet = getattr(feed.feed, "title", None)
            for entry in feed.entries[:limit]:
                dt = None
                for key in ("published", "updated"):
                    if getattr(entry, key, None):
                        try: dt = parse(getattr(entry, key)); break
                        except Exception: pass
                articles.append(NormalizedArticle(title=getattr(entry, "title", "Untitled"), url=getattr(entry, "link", ""), outlet=outlet, author=getattr(entry, "author", None), published_at=dt, summary=getattr(entry, "summary", None), source_provider="rss"))
        return [a for a in articles if a.url]
