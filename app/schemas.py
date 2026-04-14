from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional

class ActivityCreate(BaseModel):
    title: str
    distance_km: float
    duration_minutes: float
    notes: Optional[str] = None

class ActivityUpdate(BaseModel):
    title: Optional[str] = None
    distance_km: Optional[float] = None
    duration_minutes: Optional[float] = None
    notes: Optional[str] = None

class ActivityResponse(BaseModel):
    id: int
    title: str
    distance_km: float
    duration_minutes: float
    notes: Optional[str] = None
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)