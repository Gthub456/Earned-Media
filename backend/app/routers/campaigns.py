from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from ..database import get_db
from ..models import CampaignBrief
from ..schemas import CampaignCreate, CampaignRead
router=APIRouter(prefix="/campaigns", tags=["campaigns"])
@router.post("", response_model=CampaignRead)
def create_campaign(payload: CampaignCreate, db: Session=Depends(get_db)):
    obj=CampaignBrief(**payload.model_dump()); db.add(obj); db.commit(); db.refresh(obj); return obj
@router.get("", response_model=list[CampaignRead])
def list_campaigns(db: Session=Depends(get_db)): return db.execute(select(CampaignBrief)).scalars().all()
@router.get("/{campaign_id}", response_model=CampaignRead)
def get_campaign(campaign_id:int, db: Session=Depends(get_db)):
    obj=db.get(CampaignBrief, campaign_id)
    if not obj: raise HTTPException(404,"Campaign not found")
    return obj
