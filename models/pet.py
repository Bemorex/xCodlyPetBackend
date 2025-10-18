from sqlalchemy import Column, Integer, String, DateTime, Text, Boolean, ForeignKey, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base


class Pet(Base):
    __tablename__ = "pets"

    id = Column(String, primary_key=True, index=True) 
    
    user_id = Column(String, ForeignKey("users.id"), nullable=False) 
    
    name = Column(String(255), nullable=False) 
    type = Column(Integer, nullable=False) 
    breed = Column(String(255), nullable=False)  
    birth_date = Column(DateTime, nullable=False) 
    gender = Column(Integer, nullable=False) 
    
    color_primary = Column(String(100), nullable=False)  
    color_secondary = Column(JSON, nullable=True)  
    description = Column(Text, nullable=False) 
    images = Column(JSON, nullable=False) 
    
    current_status = Column(Integer, default=1) 
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())  
    
    has_pedigree = Column(Boolean, default=False) 
    fur_type = Column(String(100), nullable=True) 
    is_deceased = Column(Boolean, default=False) 
    is_neutered = Column(Boolean, default=False) 

    owner = relationship("User", back_populates="pets")
    reports = relationship("Report", back_populates="pet")

    def __repr__(self):
        return f"<Pet(id={self.id}, name={self.name}, type={self.type}, owner_id={self.user_id})>"