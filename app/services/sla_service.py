from app.repositories import sla_repository
from fastapi import HTTPException

def create_sla_service(db, sla_data):
    return sla_repository.create_sla(db, sla_data)

def create_slas_service(db, slas_data):
    return sla_repository.create_slas(db, slas_data)

def get_sla_service(db, sla_id):
    sla = sla_repository.get_sla(db, sla_id)
    if not sla:
        raise HTTPException(status_code=404, detail="SLA not found")
    return sla

def get_all_slas_service(db):
    return sla_repository.get_all_slas(db)

def update_sla_service(db, sla_id, update_data):
    sla = get_sla_service(db, sla_id)
    return sla_repository.update_sla(db, sla, update_data)

def delete_sla_service(db, sla_id):
    sla = get_sla_service(db, sla_id)
    sla_repository.delete_sla(db, sla)
