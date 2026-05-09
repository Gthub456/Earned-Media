from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from ..database import get_db
from ..models import Client
from ..schemas import ClientCreate, ClientRead, ClientUpdate
router=APIRouter(prefix="/clients", tags=["clients"])
@router.post("", response_model=ClientRead)
def create_client(payload: ClientCreate, db: Session=Depends(get_db)):
    obj=Client(**payload.model_dump()); db.add(obj); db.commit(); db.refresh(obj); return obj
@router.get("", response_model=list[ClientRead])
def list_clients(db: Session=Depends(get_db)): return db.execute(select(Client)).scalars().all()
@router.get("/{client_id}", response_model=ClientRead)
def get_client(client_id:int, db: Session=Depends(get_db)):
    obj=db.get(Client, client_id)
    if not obj: raise HTTPException(404,"Client not found")
    return obj
@router.put("/{client_id}", response_model=ClientRead)
def update_client(client_id:int, payload: ClientUpdate, db: Session=Depends(get_db)):
    obj=db.get(Client, client_id)
    if not obj: raise HTTPException(404,"Client not found")
    for k,v in payload.model_dump(exclude_unset=True).items(): setattr(obj,k,v)
    db.commit(); db.refresh(obj); return obj
