from app.repositories import task_repository
from fastapi import HTTPException

def create_task_service(db, task_data):
    return task_repository.create_task(db, task_data)

def create_tasks_service(db, tasks_data):
    return task_repository.create_tasks(db, tasks_data)

def get_task_service(db, task_id):
    task = task_repository.get_task(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

def get_all_tasks_service(db):
    return task_repository.get_all_tasks(db)

def update_task_service(db, task_id, update_data):
    task = get_task_service(db, task_id)
    return task_repository.update_task(db, task, update_data)

def delete_task_service(db, task_id):
    task = get_task_service(db, task_id)
    task_repository.delete_task(db, task)