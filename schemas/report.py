from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class ReportBase(BaseModel):
    pet_id: str
    report_type: int
    incident_date: datetime
    incident_time: str
    last_seen_location: str
    latitude: float
    longitude: float
    circumstances: str
    reward_amount: float = 0.0
    images: Optional[List[str]] = None


class ReportCreate(ReportBase):
    user_id: str


class ReportUpdate(BaseModel):
    incident_date: Optional[datetime] = None
    incident_time: Optional[str] = None
    last_seen_location: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    circumstances: Optional[str] = None
    reward_amount: Optional[float] = None
    images: Optional[List[str]] = None
    status: Optional[int] = None


class ReportResponse(ReportBase):
    id: str
    user_id: str
    status: int
    created_at: datetime
    resolved_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class ReportWithDetails(ReportResponse):
    pet_info: Optional[dict] = None
    user_info: Optional[dict] = None