from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session
from sqlalchemy import select
from ..database import get_db
from ..models import PitchRecommendation
from ..schemas import RecommendationGenerateRequest, RecommendationRead
from ..services.recommendations.generator import generate_recommendations
from ..services.exports.csv_export import recommendations_to_csv
from ..services.exports.markdown_export import recommendations_to_markdown
router=APIRouter(prefix="/recommendations", tags=["recommendations"])
@router.post("/generate", response_model=list[RecommendationRead])
def generate(payload: RecommendationGenerateRequest, db: Session=Depends(get_db)):
    try: return generate_recommendations(db, payload.campaign_brief_id, payload.reporter_ids)
    except ValueError as exc: raise HTTPException(404, str(exc))
@router.get("", response_model=list[RecommendationRead])
def list_recs(db: Session=Depends(get_db)): return db.execute(select(PitchRecommendation).order_by(PitchRecommendation.relevance_score.desc())).scalars().all()
@router.get("/export.csv")
def export_csv(db: Session=Depends(get_db)):
    recs=db.execute(select(PitchRecommendation).order_by(PitchRecommendation.relevance_score.desc())).scalars().all()
    return Response(recommendations_to_csv(recs), media_type="text/csv", headers={"Content-Disposition":"attachment; filename=recommendations.csv"})
@router.get("/export.md")
def export_md(db: Session=Depends(get_db)):
    recs=db.execute(select(PitchRecommendation).order_by(PitchRecommendation.relevance_score.desc())).scalars().all()
    return Response(recommendations_to_markdown(recs), media_type="text/markdown")
@router.get("/{recommendation_id}", response_model=RecommendationRead)
def get_rec(recommendation_id:int, db: Session=Depends(get_db)):
    obj=db.get(PitchRecommendation, recommendation_id)
    if not obj: raise HTTPException(404,"Recommendation not found")
    return obj
