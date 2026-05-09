from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas import AnalysisRunRequest
from ..services.analysis import run_analysis, STATUS
router=APIRouter(prefix="/analysis", tags=["analysis"])
@router.post("/run")
def run(payload: AnalysisRunRequest, db: Session=Depends(get_db)): return run_analysis(db, payload.reporter_id)
@router.get("/status")
def status(): return STATUS
