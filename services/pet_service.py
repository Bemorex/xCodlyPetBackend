from sqlalchemy.orm import Session, joinedload
from sqlalchemy.exc import IntegrityError
from typing import Optional, List
import uuid
from datetime import datetime

from models.pet import Pet
from models.user import User
from schemas.pet import PetCreate, PetUpdate


class PetService:
    
    @staticmethod
    def create_pet(db: Session, pet_data: PetCreate) -> Optional[Pet]:
        """Create a new pet"""
        try:
            pet_id = str(uuid.uuid4())
            
            db_pet = Pet(
                id=pet_id,
                user_id=pet_data.user_id,
                name=pet_data.name,
                type=pet_data.type,
                breed=pet_data.breed,
                birth_date=pet_data.birth_date,
                gender=pet_data.gender,
                color_primary=pet_data.color_primary,
                color_secondary=pet_data.color_secondary,
                description=pet_data.description,
                images=pet_data.images,
                current_status=1, 
                has_pedigree=pet_data.has_pedigree,
                fur_type=pet_data.fur_type,
                is_deceased=pet_data.is_deceased,
                is_neutered=pet_data.is_neutered,
                created_at=datetime.utcnow()
            )
            
            db.add(db_pet)
            db.commit()
            db.refresh(db_pet)
            return db_pet
            
        except IntegrityError:
            db.rollback()
            return None
    
    @staticmethod
    def get_pet_by_id(db: Session, pet_id: str) -> Optional[Pet]:
        """Get pet by ID with owner info"""
        return db.query(Pet).options(joinedload(Pet.owner)).filter(
            Pet.id == pet_id, 
            Pet.current_status != 5 
        ).first()
    
    @staticmethod
    def get_all_pets(db: Session, skip: int = 0, limit: int = 100) -> List[Pet]:
        """Get all pets ordered by creation date (excluding deceased)"""
        return db.query(Pet).options(joinedload(Pet.owner)).filter(
            Pet.current_status != 5 
        ).order_by(Pet.created_at.desc()).offset(skip).limit(limit).all()
    
    @staticmethod
    def get_user_pets(db: Session, user_id: str) -> List[Pet]:
        """Get all pets owned by a specific user"""
        return db.query(Pet).options(joinedload(Pet.owner)).filter(
            Pet.user_id == user_id,
            Pet.current_status != 5   
        ).order_by(Pet.created_at.desc()).all()
    
    @staticmethod
    def get_pets_by_status(db: Session, status: int, skip: int = 0, limit: int = 100) -> List[Pet]:
        """Get pets by status (lost, found, adoption, etc.)"""
        return db.query(Pet).options(joinedload(Pet.owner)).filter(
            Pet.current_status == status
        ).order_by(Pet.created_at.desc()).offset(skip).limit(limit).all()
    
    @staticmethod
    def update_pet(db: Session, pet_id: str, pet_data: PetUpdate, user_id: str) -> Optional[Pet]:
        """Update pet information (only by owner)"""
        pet = db.query(Pet).filter(
            Pet.id == pet_id,
            Pet.user_id == user_id  
        ).first()
        
        if not pet:
            return None
        
        update_data = pet_data.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(pet, field, value)
        
        pet.updated_at = datetime.utcnow()
        
        try:
            db.commit()
            db.refresh(pet)
            return pet
        except IntegrityError:
            db.rollback()
            return None
    
    @staticmethod
    def delete_pet(db: Session, pet_id: str, user_id: str) -> bool:
        """Soft delete a pet (only by owner)"""
        pet = db.query(Pet).filter(
            Pet.id == pet_id,
            Pet.user_id == user_id  
        ).first()
        
        if not pet:
            return False
        
        pet.current_status = 5  
        pet.updated_at = datetime.utcnow()
        
        db.commit()
        return True
    
    @staticmethod
    def generate_pet_id() -> str:
        """Generate a unique pet ID"""
        return str(uuid.uuid4())