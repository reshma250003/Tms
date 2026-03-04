from sqlalchemy.orm import Session
from app.models.sla_model import SLA

def create_sla(db: Session, sla_data):
    sla = SLA(**sla_data.model_dump())
    db.add(sla)
    db.commit()
    db.refresh(sla)
    return sla

def create_slas(db: Session, slas_data):
    slas = [SLA(**sla_data.model_dump()) for sla_data in slas_data]
    db.add_all(slas)
    db.commit()
    for sla in slas:
        db.refresh(sla)
    return slas

def get_sla(db: Session, sla_id: int):
    return db.query(SLA).filter(SLA.id == sla_id).first()

def get_all_slas(db: Session):
    return db.query(SLA).all()

def update_sla(db: Session, sla, update_data):
    for key, value in update_data.model_dump(exclude_unset=True).items():
        setattr(sla, key, value)
    db.commit()
    db.refresh(sla)
    return sla

def delete_sla(db: Session, sla):
    db.delete(sla)
    db.commit()
