from sqlalchemy import Column, Integer, String, Boolean, DateTime
from app.db.database import Base
from datetime import datetime

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(String, nullable=True)
    type = Column(String(50), nullable=False, default="task")
    priority = Column(String(50), nullable=False, default="medium")
    projectId = Column(String(255), nullable=True)
    teamId = Column(String(255), nullable=True)
    status = Column(String(50), default="pending")
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)