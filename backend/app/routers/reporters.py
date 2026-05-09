from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from ..database import get_db
from ..models import Reporter, ReporterProfile
from ..schemas import ReporterRead, ReporterProfileRead
router=APIRouter(prefix="/reporters", tags=["reporters"])
@router.get("", response_model=list[ReporterRead])
def list_reporters(db: Session=Depends(get_db)): return db.execute(select(Reporter)).scalars().all()
@router.get("/{reporter_id}", response_model=ReporterRead)
def get_reporter(reporter_id:int, db: Session=Depends(get_db)):
    obj=db.get(Reporter, reporter_id)
    if not obj: raise HTTPException(404,"Reporter not found")
    return obj
@router.get("/{reporter_id}/profile", response_model=ReporterProfileRead)
def get_profile(reporter_id:int, db: Session=Depends(get_db)):
    obj=db.execute(select(ReporterProfile).where(ReporterProfile.reporter_id==reporter_id).order_by(ReporterProfile.created_at.desc())).scalars().first()
    if not obj: raise HTTPException(404,"Reporter profile not found; run analysis first")
    return obj
