from sqlalchemy.orm import Session, joinedload
from sqlalchemy.exc import IntegrityError
from sqlalchemy import and_
from typing import Optional, List, Dict, Any
import uuid
from datetime import datetime

from models.report import Report
from models.pet import Pet
from models.user import User
from schemas.report import ReportCreate, ReportUpdate


class ReportService:
    
    @staticmethod
    def create_report(db: Session, report_data: ReportCreate) -> Optional[Report]:
        """Create a new report"""
        try:
            report_id = str(uuid.uuid4())
            
            pet = db.query(Pet).filter(Pet.id == report_data.pet_id).first()
            if not pet:
                return None
            
            db_report = Report(
                id=report_id,
                pet_id=report_data.pet_id,
                user_id=report_data.user_id,
                report_type=report_data.report_type,
                incident_date=report_data.incident_date,
                incident_time=report_data.incident_time,
                last_seen_location=report_data.last_seen_location,
                latitude=report_data.latitude,
                longitude=report_data.longitude,
                circumstances=report_data.circumstances,
                reward_amount=report_data.reward_amount,
                images=report_data.images,
                status=1,  
                created_at=datetime.utcnow()
            )
            
            db.add(db_report)
            db.commit()
            db.refresh(db_report)
            return db_report
            
        except IntegrityError:
            db.rollback()
            return None
    
    @staticmethod
    def get_report_by_id(db: Session, report_id: str) -> Optional[Dict[str, Any]]:
        """Get report by ID with expanded pet and user info"""
        report = db.query(Report).options(
            joinedload(Report.pet),
            joinedload(Report.user)
        ).filter(Report.id == report_id).first()
        
        if not report:
            return None

        expanded_report = {
            "id": report.id,
            "pet_id": report.pet_id,
            "user_id": report.user_id,
            "report_type": report.report_type,
            "incident_date": report.incident_date,
            "incident_time": report.incident_time,
            "last_seen_location": report.last_seen_location,
            "latitude": report.latitude,
            "longitude": report.longitude,
            "circumstances": report.circumstances,
            "reward_amount": report.reward_amount,
            "images": report.images,
            "status": report.status,
            "created_at": report.created_at,
            "resolved_at": report.resolved_at,
            "xPetInfo": {
                "xName": report.pet.name,
                "xType": report.pet.type,
                "xImage": report.pet.images,
                "xColorPrimary": report.pet.color_primary,
                "xBirthDate": report.pet.birth_date
            } if report.pet else None,
            "xUserInfo": {
                "xName": report.user.name,
                "xEmail": report.user.email,
                "xPhone": report.user.phone
            } if report.user else None
        }
        
        return expanded_report
    
    @staticmethod
    def get_all_reports(db: Session, skip: int = 0, limit: int = 100) -> List[Report]:
        """Get all reports ordered by creation date"""
        return db.query(Report).options(
            joinedload(Report.pet),
            joinedload(Report.user)
        ).order_by(Report.created_at.desc()).offset(skip).limit(limit).all()
    
    @staticmethod
    def get_user_reports(db: Session, user_id: str) -> List[Dict[str, Any]]:
        """Get all reports by a specific user with expanded info"""
        reports = db.query(Report).options(
            joinedload(Report.pet),
            joinedload(Report.user)
        ).filter(Report.user_id == user_id).order_by(Report.created_at.desc()).all()
        
        expanded_reports = []
        for report in reports:
            expanded_report = ReportService.get_report_by_id(db, report.id)
            if expanded_report:
                expanded_reports.append(expanded_report)
        
        return expanded_reports
    
    @staticmethod
    def get_reports_by_type(db: Session, report_type: int, skip: int = 0, limit: int = 100) -> List[Report]:
        """Get reports by type (lost, found, adoption)"""
        return db.query(Report).options(
            joinedload(Report.pet),
            joinedload(Report.user)
        ).filter(Report.report_type == report_type).order_by(
            Report.created_at.desc()
        ).offset(skip).limit(limit).all()
    
    @staticmethod
    def get_reports_stats(db: Session) -> Dict[str, int]:
        """Get reports statistics (like getReportsStats in frontend)"""
        all_reports = db.query(Report).all()
        
        total = len(all_reports)
        active = len([r for r in all_reports if r.status == 1])
        resolved = len([r for r in all_reports if r.status == 2])
        with_reward = len([r for r in all_reports if r.reward_amount > 0])
        
        lost_pets = len([r for r in all_reports if r.report_type == 1])
        found_pets = len([r for r in all_reports if r.report_type == 2])
        adoptions = len([r for r in all_reports if r.report_type == 3])
        
        return {
            "total": total,
            "active": active,
            "resolved": resolved,
            "withReward": with_reward,
            "lostPets": lost_pets,
            "foundPets": found_pets,
            "adoptions": adoptions
        }
    
    @staticmethod
    def update_report(db: Session, report_id: str, report_data: ReportUpdate, user_id: str) -> Optional[Report]:
        """Update report information (only by owner)"""
        report = db.query(Report).filter(
            Report.id == report_id,
            Report.user_id == user_id  
        ).first()
        
        if not report:
            return None
        
        update_data = report_data.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(report, field, value)
        
        if report_data.status == 2 and report.status != 2:
            report.resolved_at = datetime.utcnow()
        
        try:
            db.commit()
            db.refresh(report)
            return report
        except IntegrityError:
            db.rollback()
            return None
    
    @staticmethod
    def delete_report(db: Session, report_id: str, user_id: str) -> bool:
        """Delete a report (only by owner)"""
        report = db.query(Report).filter(
            Report.id == report_id,
            Report.user_id == user_id 
        ).first()
        
        if not report:
            return False
        
        db.delete(report)
        db.commit()
        return True
    
    @staticmethod
    def generate_report_id() -> str:
        """Generate a unique report ID"""
        return str(uuid.uuid4())