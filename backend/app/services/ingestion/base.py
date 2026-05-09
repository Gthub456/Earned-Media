from dataclasses import dataclass
from datetime import datetime
from urllib.parse import urlparse, urlunparse
import re

@dataclass
class NormalizedArticle:
    title: str
    url: str
    outlet: str | None = None
    author: str | None = None
    published_at: datetime | None = None
    body: str | None = None
    summary: str | None = None
    keywords: str | None = None
    source_provider: str = "unknown"
    language: str = "en"

    @property
    def canonical_url(self) -> str:
        return canonicalize_url(self.url)

    @property
    def domain(self) -> str | None:
        host = urlparse(self.url).netloc.lower().removeprefix("www.")
        return host or None


def canonicalize_url(url: str) -> str:
    parsed = urlparse((url or "").strip())
    if not parsed.scheme:
        parsed = urlparse("https://" + (url or "").strip())
    path = re.sub(r"/+$", "", parsed.path)
    return urlunparse((parsed.scheme.lower(), parsed.netloc.lower().removeprefix("www."), path, "", "", ""))


def normalize_name(name: str | None) -> str:
    return re.sub(r"\s+", " ", (name or "Unknown Reporter").strip().lower())
