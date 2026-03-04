from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.sla_schema import SLACreate, SLAUpdate, SLAResponse
from app.services import sla_service
from typing import List, Union

router = APIRouter(prefix="/slas", tags=["SLAs"])

@router.post("/", response_model=Union[List[SLAResponse], SLAResponse])
def create_sla(sla: Union[List[SLACreate], SLACreate], db: Session = Depends(get_db)):
    if isinstance(sla, list):
        return sla_service.create_slas_service(db, sla)
    return sla_service.create_sla_service(db, sla)

@router.get("/{sla_id}", response_model=SLAResponse)
def get_sla(sla_id: int, db: Session = Depends(get_db)):
    return sla_service.get_sla_service(db, sla_id)

@router.get("/", response_model=List[SLAResponse])
def get_all_slas(db: Session = Depends(get_db)):
    return sla_service.get_all_slas_service(db)

@router.put("/{sla_id}", response_model=SLAResponse)
def update_sla(sla_id: int, sla: SLAUpdate, db: Session = Depends(get_db)):
    return sla_service.update_sla_service(db, sla_id, sla)

@router.delete("/{sla_id}")
def delete_sla(sla_id: int, db: Session = Depends(get_db)):
    sla_service.delete_sla_service(db, sla_id)
    return {"message": "SLA deleted successfully"}
