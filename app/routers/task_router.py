from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.task_schema import TaskCreate, TaskUpdate, TaskResponse
from app.services import task_service
from typing import List, Union

router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.post("/", response_model=Union[List[TaskResponse], TaskResponse])
def create_task(task: Union[List[TaskCreate], TaskCreate], db: Session = Depends(get_db)):
    if isinstance(task, list):
        return task_service.create_tasks_service(db, task)
    return task_service.create_task_service(db, task)

@router.get("/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
    return task_service.get_task_service(db, task_id)

@router.get("/", response_model=list[TaskResponse])
def get_all_tasks(db: Session = Depends(get_db)):
    return task_service.get_all_tasks_service(db)

@router.put("/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task: TaskUpdate, db: Session = Depends(get_db)):
    return task_service.update_task_service(db, task_id, task)

@router.delete("/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task_service.delete_task_service(db, task_id)
    return {"message": "Task deleted successfully"}