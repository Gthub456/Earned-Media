from io import StringIO
from app.services.ingestion.csv_import import parse_csv
from app.services.ingestion.base import canonicalize_url

def test_csv_import_normalizes_rows():
    rows = parse_csv(StringIO("title,url,outlet,author,published_at\nStory,https://www.Example.com/a?x=1,Outlet,Jane Doe,2026-01-01\n"))
    assert len(rows) == 1
    assert rows[0].author == "Jane Doe"
    assert rows[0].domain == "example.com"

def test_canonicalize_url_strips_query_and_www():
    assert canonicalize_url("https://www.Example.com/path/?utm=1") == "https://example.com/path"
