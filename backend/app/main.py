import logging
from fastapi import FastAPI
from .database import init_db
from .routers import clients, campaigns, articles, analysis, reporters, recommendations
logging.basicConfig(level=logging.INFO)
app = FastAPI(title="Earned Media Intelligence Engine", version="0.1.0", description="Human-led PR research and pitch strategy; no spam automation.")
@app.on_event("startup")
def startup() -> None: init_db()
@app.get("/health")
def health(): return {"status":"ok", "ethics":"This tool supports human-led media research and pitch strategy. It does not guarantee coverage and should not be used for automated spam outreach."}
app.include_router(clients.router); app.include_router(campaigns.router); app.include_router(articles.router); app.include_router(analysis.router); app.include_router(reporters.router); app.include_router(recommendations.router)
