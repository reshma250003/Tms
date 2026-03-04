from sqlalchemy.orm import Session
from app.models.task_model import Task

def create_task(db: Session, task_data):
    task = Task(**task_data.dict())
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

def create_tasks(db: Session, tasks_data):
    tasks = [Task(**task_data.dict()) for task_data in tasks_data]
    db.add_all(tasks)
    db.commit()
    for task in tasks:
        db.refresh(task)
    return tasks

def get_task(db: Session, task_id: int):
    return db.query(Task).filter(Task.id == task_id).first()

def get_all_tasks(db: Session):
    return db.query(Task).all()

def update_task(db: Session, task, update_data):
    for key, value in update_data.dict(exclude_unset=True).items():
        setattr(task, key, value)
    db.commit()
    db.refresh(task)
    return task

def delete_task(db: Session, task):
    db.delete(task)
    db.commit()