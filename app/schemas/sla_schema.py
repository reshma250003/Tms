from pydantic import BaseModel
from typing import Optional

class SLABase(BaseModel):
    ticketType: str
    priority: str
    responseTimeMinutes: int
    resolutionTimeMinutes: int
    warningBeforeMinutes: Optional[int] = None

class SLACreate(SLABase):
    pass

class SLAUpdate(BaseModel):
    ticketType: Optional[str] = None
    priority: Optional[str] = None
    responseTimeMinutes: Optional[int] = None
    resolutionTimeMinutes: Optional[int] = None
    warningBeforeMinutes: Optional[int] = None

class SLAResponse(SLABase):
    id: int

    class Config:
        from_attributes = True
