from sqlalchemy import Column, Integer, String
from app.db.database import Base

class SLA(Base):
    __tablename__ = "slas"

    id = Column(Integer, primary_key=True, index=True)
    ticketType = Column(String(50), nullable=False)
    priority = Column(String(50), nullable=False)
    responseTimeMinutes = Column(Integer, nullable=False)
    resolutionTimeMinutes = Column(Integer, nullable=False)
    warningBeforeMinutes = Column(Integer, nullable=True)
