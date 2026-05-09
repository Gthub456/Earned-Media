# Earned Media Intelligence Engine MVP Plan

1. Scaffold a Python FastAPI backend with SQLAlchemy models, Pydantic schemas, routers, service adapters, deterministic NLP/scoring/recommendation logic, and pytest coverage.
2. Use SQLite by default through `DATABASE_URL`, keeping SQLAlchemy abstractions compatible with Postgres later.
3. Add provider adapters for CSV, RSS, GDELT, NewsAPI, plus stubs for paid media databases.
4. Add CLI commands for seeding demo data, importing demo CSV, running analysis, and generating recommendations.
5. Add a Streamlit MVP dashboard for client setup, campaign setup, imports/search, analysis, reporter profiles, and recommendations/export.
6. Document setup, usage, data-source configuration, ethics/compliance, architecture, limitations, and roadmap in README.
