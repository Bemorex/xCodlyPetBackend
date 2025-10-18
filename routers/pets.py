from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from database import get_db
from schemas.pet import PetCreate, PetUpdate, PetResponse
from services.pet_service import PetService
from auth.auth_utils import get_current_active_user
from models.user import User

router = APIRouter(prefix="/pets", tags=["Pets"])

@router.post("/", response_model=PetResponse, status_code=status.HTTP_201_CREATED)
async def create_pet(
    pet_data: PetCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Create a new pet (only authenticated users can create pets for themselves)"""
    
    if pet_data.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only create pets for yourself"
        )
    
    new_pet = PetService.create_pet(db, pet_data)
    if not new_pet:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not create pet"
        )
    
    return new_pet

@router.get("/", response_model=List[PetResponse])
async def get_all_pets(
    skip: int = 0,
    limit: int = 100,
    status_filter: Optional[int] = Query(None, description="Filter by pet status"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get all pets with optional status filter"""
    
    if status_filter:
        pets = PetService.get_pets_by_status(db, status_filter, skip, limit)
    else:
        pets = PetService.get_all_pets(db, skip, limit)
    
    return pets

@router.get("/user/{user_id}", response_model=List[PetResponse])
async def get_user_pets(
    user_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get all pets owned by a specific user"""
    pets = PetService.get_user_pets(db, user_id)
    return pets

@router.get("/my-pets", response_model=List[PetResponse])
async def get_my_pets(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get all pets owned by current user"""
    pets = PetService.get_user_pets(db, current_user.id)
    return pets

@router.get("/generate-id")
async def generate_pet_id(current_user: User = Depends(get_current_active_user)):
    """Generate a unique pet ID"""
    pet_id = PetService.generate_pet_id()
    return {"id": pet_id}

@router.get("/{pet_id}", response_model=PetResponse)
async def get_pet(
    pet_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get pet by ID"""
    pet = PetService.get_pet_by_id(db, pet_id)
    if not pet:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pet not found"
        )
    return pet

@router.put("/{pet_id}", response_model=PetResponse)
async def update_pet(
    pet_id: str,
    pet_data: PetUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Update pet information (only by owner)"""
    updated_pet = PetService.update_pet(db, pet_id, pet_data, current_user.id)
    if not updated_pet:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pet not found or you don't have permission to update it"
        )
    return updated_pet

@router.delete("/{pet_id}")
async def delete_pet(
    pet_id: str,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Delete pet (soft delete, only by owner)"""
    success = PetService.delete_pet(db, pet_id, current_user.id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pet not found or you don't have permission to delete it"
        )
    return {"message": "Pet deleted successfully"}