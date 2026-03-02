from pydantic import BaseModel
from typing import Optional

class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    type: str
    priority: str
    projectId: Optional[str] = None
    teamId: Optional[str] = None

class TaskCreate(TaskBase):
    pass

class TaskUpdate(BaseModel):
    title: Optional[str]
    description: Optional[str]
    type: Optional[str]
    priority: Optional[str]
    projectId: Optional[str]
    teamId: Optional[str]
    status: Optional[str]

class TaskResponse(TaskBase):
    id: int
    status: str

    class Config:
        from_attributes = True