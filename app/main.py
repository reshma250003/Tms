from fastapi import FastAPI,HTTPException,Depends
from pydantic import BaseModel
from typing import List,Annotated
from app.models import task_model, sla_model
from sqlalchemy.orm import Session
from app.routers import task_router, sla_router
from app.db.database import Base, engine, SessionLocal  

app = FastAPI(title="TMS Backend")  

app.include_router(task_router.router)
app.include_router(sla_router.router)
task_model.Base.metadata.create_all(bind=engine)  # Create tables if they don't exist
sla_model.Base.metadata.create_all(bind=engine)  # Create SLA tables
db_dependency = Annotated[Session, Depends(SessionLocal)]
# from fastapi import FastAPI, Depends
# from sqlalchemy.orm import Session
# from sqlalchemy import text
# from app.db.database import get_db

# app = FastAPI()

# @app.get("/db-test")
# def test_db(db: Session = Depends(get_db)):
#     try:
#         db.execute(text("SELECT 1"))
#         return {"message": "Database connected successfully"}
#     except Exception as e:
#         return {"error": str(e)}