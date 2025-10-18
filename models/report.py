from sqlalchemy import Column, Integer, String, DateTime, Text, Float, ForeignKey, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base


class Report(Base):
    __tablename__ = "reports"

    id = Column(String, primary_key=True, index=True)  
    
    pet_id = Column(String, ForeignKey("pets.id"), nullable=False) 
    user_id = Column(String, ForeignKey("users.id"), nullable=False) 
    
    report_type = Column(Integer, nullable=False) 
    incident_date = Column(DateTime, nullable=False) 
    incident_time = Column(String(10), nullable=False) 
    
    last_seen_location = Column(Text, nullable=False) 
    latitude = Column(Float, nullable=False)  
    longitude = Column(Float, nullable=False) 
    
    circumstances = Column(Text, nullable=False)  
    reward_amount = Column(Float, default=0.0)  
    images = Column(JSON, nullable=True) 
    
    status = Column(Integer, default=1) 
    created_at = Column(DateTime(timezone=True), server_default=func.now()) 
    resolved_at = Column(DateTime(timezone=True), nullable=True)  

    pet = relationship("Pet", back_populates="reports")
    user = relationship("User", back_populates="reports")

    def __repr__(self):
        return f"<Report(id={self.id}, type={self.report_type}, pet_id={self.pet_id}, status={self.status})>"