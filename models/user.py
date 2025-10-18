from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, index=True) 
    
    name = Column(String(255), nullable=False) 
    email = Column(String(255), unique=True, index=True, nullable=False) 
    password_hash = Column(String(255), nullable=False) 
    phone = Column(String(20), nullable=True) 
    photo = Column(Text, nullable=True) 
    direction = Column(Text, nullable=True) 
    
    status = Column(Integer, default=1) 
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    pets = relationship("Pet", back_populates="owner")
    reports = relationship("Report", back_populates="user")

    def __repr__(self):
        return f"<User(id={self.id}, email={self.email}, name={self.name})>"