# Earned Media Intelligence Engine

A local-first MVP for PR and earned-media strategy. It helps a practitioner import or discover relevant articles, profile reporters, score reporter/client fit, and produce human-reviewed pitch cards.

> **Compliance note:** “This tool supports human-led media research and pitch strategy. It does not guarantee coverage and should not be used for automated spam outreach.”

## What it does

- Creates clients and campaign briefs.
- Imports article metadata/text from CSV exports and optional public providers.
- Searches GDELT without a paid key and NewsAPI when `NEWS_API_KEY` is configured.
- Parses RSS feeds supplied by the user.
- Deduplicates articles by canonical URL.
- Groups articles by outlet and byline.
- Runs deterministic NLP for keywords, entities, themes, quote/source-type heuristics, and reporter profiles.
- Scores reporters with a transparent rules-based model.
- Generates reporter-specific pitch cards with caveats, subject-line ideas, evidence needs, and exportable CSV/Markdown.

## What it does not do

- It does **not** send emails or automate outreach.
- It does **not** scrape full articles from sites or bypass paywalls/terms.
- It does **not** guarantee coverage or claim predictive certainty.
- It does **not** fabricate reporter preferences, quotes, emails, or article claims.

## Architecture

```text
backend/app
  main.py                 FastAPI app and router registration
  config.py               Environment-backed settings
  database.py             SQLAlchemy engine/session setup
  models/                 SQLAlchemy models for clients, campaigns, articles, analyses, profiles, recommendations
  routers/                REST API routes
  services/ingestion/     CSV, GDELT, NewsAPI, RSS adapters and paid-integration stubs
  services/nlp/           Text cleaning, keywords, entities, themes, quotes, embedding adapter
  services/scoring/       Relevance, confidence, archetype logic
  services/recommendations Deterministic pitch-card generator and LLM abstraction stub
  services/exports/       CSV and Markdown exports
frontend/                 Streamlit MVP dashboard
examples/demo_articles.csv Demo import data
```

SQLite is the default database via `DATABASE_URL=sqlite:///./earned_media.db`. The data access layer uses SQLAlchemy so Postgres can be introduced later.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
cp .env.example .env
```

Optional environment variables:

| Variable | Purpose |
| --- | --- |
| `DATABASE_URL` | SQLAlchemy database URL. Defaults to local SQLite. |
| `NEWS_API_KEY` | Enables NewsAPI search. Optional. |
| `OPENAI_API_KEY` | Reserved for future grounded LLM generation. Optional. |
| `EMBEDDING_PROVIDER` | Embedding adapter selector. `none` by default. |
| `LLM_PROVIDER` | `none` by default; deterministic templates run without a key. |

## Run locally

From the repo root:

```bash
source .venv/bin/activate
uvicorn app.main:app --reload --app-dir backend
```

In another terminal:

```bash
source .venv/bin/activate
streamlit run frontend/streamlit_app.py
```

Open the API docs at <http://localhost:8000/docs> and the dashboard at the URL printed by Streamlit.

## Demo workflow

```bash
source .venv/bin/activate
python -m app.cli seed
python -m app.cli ingest-demo
python -m app.cli analyze
python -m app.cli recommend
```

If running from the repo root, set the app path for CLI commands:

```bash
PYTHONPATH=backend python -m app.cli ingest-demo
PYTHONPATH=backend python -m app.cli analyze
PYTHONPATH=backend python -m app.cli recommend
```

Then start the backend and frontend as above. You should see a demo client, campaign, imported articles, reporter profiles, and generated recommendations.

## API endpoints

- `POST /clients`, `GET /clients`, `GET /clients/{id}`, `PUT /clients/{id}`
- `POST /campaigns`, `GET /campaigns`, `GET /campaigns/{id}`
- `POST /articles/import/csv`, `POST /articles/search`, `GET /articles`, `GET /articles/{id}`
- `POST /analysis/run`, `GET /analysis/status`
- `GET /reporters`, `GET /reporters/{id}`, `GET /reporters/{id}/profile`
- `POST /recommendations/generate`, `GET /recommendations`, `GET /recommendations/{id}`
- `GET /recommendations/export.csv`, `GET /recommendations/export.md`

## Data-source configuration

- **CSV import:** upload a CSV with columns like `title,url,outlet,author,published_at,body,summary,keywords`.
- **GDELT:** no key required; searches the public GDELT DOC API and stores returned metadata.
- **NewsAPI:** set `NEWS_API_KEY`; if absent, the app logs that NewsAPI is disabled and continues.
- **RSS:** provide feed URLs in the dashboard/API.
- **Paid databases:** Muck Rack/Cision/Meltwater/Propel are represented by stubs only; the MVP expects user-owned exports rather than paid API integrations.

## Scoring model

Reporter relevance is rules-based and transparent:

- Topic similarity: 30%
- Recent coverage: 15%
- Frequency: 15%
- Source fit: 10%
- Competitor/adjacent-company coverage: 10%
- Outlet/audience fit: 10%
- Novelty/white-space: 5%
- Exclusion/conflict penalty: 5%

Confidence is higher when the reporter has several recent articles, body text is available, and bylines are unambiguous. Snippet-only or sparse histories are marked lower confidence.

## Ethics and compliance

- Use this for research, positioning, and human-led strategy only.
- Do not use it for automated spam outreach.
- Do not scrape pages where terms or robots rules disallow it.
- Store only article metadata/text that you have the right to use.
- Treat low-confidence analyses as directional and verify before outreach.
- Avoid deceptive, manipulative, or fake-personalized pitches.

## Testing

```bash
PYTHONPATH=backend pytest backend/app/tests
```

## Known limitations / TODOs

- NLP is deterministic and lightweight; spaCy/entity models or embeddings can improve recall later.
- GDELT byline and body text availability are limited, so many public-provider records may be lower confidence.
- The LLM abstraction is intentionally conservative; deterministic templates are the default.
- No authentication or multi-user permissions are included in the MVP.
- Background jobs run synchronously for local simplicity.
- Postgres/pgvector support is planned but not wired into migrations yet.

## Future roadmap

- Add Alembic migrations and Postgres deployment profile.
- Add optional OpenAI grounded summarization with stored prompt/output audit logs.
- Add richer visualizations for trend emergence and reporter beat shifts.
- Add secure user accounts and workspace-level permissions.
- Add connectors for user-authorized exports from media databases.
