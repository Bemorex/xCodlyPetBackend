from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class PetBase(BaseModel):
    name: str
    type: int
    breed: str
    birth_date: datetime
    gender: int 
    color_primary: str
    color_secondary: Optional[List[str]] = None
    description: str
    images: List[str]
    has_pedigree: bool = False
    fur_type: Optional[str] = None
    is_deceased: bool = False
    is_neutered: bool = False


class PetCreate(PetBase):
    user_id: str


class PetUpdate(BaseModel):
    name: Optional[str] = None
    breed: Optional[str] = None
    birth_date: Optional[datetime] = None
    gender: Optional[int] = None
    color_primary: Optional[str] = None
    color_secondary: Optional[List[str]] = None
    description: Optional[str] = None
    images: Optional[List[str]] = None
    current_status: Optional[int] = None
    has_pedigree: Optional[bool] = None
    fur_type: Optional[str] = None
    is_deceased: Optional[bool] = None
    is_neutered: Optional[bool] = None


class PetResponse(PetBase):
    id: str
    user_id: str
    current_status: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True