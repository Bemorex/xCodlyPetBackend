from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from typing import Optional
import uuid
from datetime import datetime
from models.user import User
from schemas.user import UserCreate, UserUpdate
from auth.auth_utils import get_password_hash


class UserService:
    
    @staticmethod
    def create_user(db: Session, user_data: UserCreate) -> Optional[User]:
        """Create a new user"""
        try:
            user_id = str(uuid.uuid4())
            
            hashed_password = get_password_hash(user_data.password)
            
            db_user = User(
                id=user_id,
                name=user_data.name,
                email=user_data.email,
                password_hash=hashed_password,
                phone=user_data.phone,
                photo=user_data.photo,
                direction=user_data.direction,
                status=1, 
                created_at=datetime.utcnow()
            )
            
            db.add(db_user)
            db.commit()
            db.refresh(db_user)
            return db_user
            
        except IntegrityError:
            db.rollback()
            return None  
    
    @staticmethod
    def get_user_by_email(db: Session, email: str) -> Optional[User]:
        """Get user by email"""
        return db.query(User).filter(User.email == email).first()
    
    @staticmethod
    def get_user_by_id(db: Session, user_id: str) -> Optional[User]:
        """Get user by ID"""
        return db.query(User).filter(User.id == user_id).first()
    
    @staticmethod
    def update_user(db: Session, user_id: str, user_data: UserUpdate) -> Optional[User]:
        """Update user information"""
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            return None
        
        update_data = user_data.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(user, field, value)
        
        user.updated_at = datetime.utcnow()
        
        try:
            db.commit()
            db.refresh(user)
            return user
        except IntegrityError:
            db.rollback()
            return None
    
    @staticmethod
    def get_all_users(db: Session, skip: int = 0, limit: int = 100):
        """Get all users with pagination"""
        return db.query(User).filter(User.status == 1).offset(skip).limit(limit).all()
    
    @staticmethod
    def deactivate_user(db: Session, user_id: str) -> bool:
        """Deactivate a user (soft delete)"""
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            return False
        
        user.status = 2  
        user.updated_at = datetime.utcnow()
        
        db.commit()
        return True