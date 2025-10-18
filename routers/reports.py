from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional, Dict, Any

from database import get_db
from schemas.report import ReportCreate, ReportUpdate, ReportResponse, ReportWithDetails
from services.report_service import ReportService
from auth.auth_utils import get_current_active_user
from models.user import User

router = APIRouter(prefix="/reports", tags=["Reports"])

@router.post("/", response_model=ReportResponse, status_code=status.HTTP_201_CREATED)
async def create_report(
    report_data: ReportCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Create a new report (only authenticated users can create reports for themselves)"""
    
    if report_data.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only create reports for yourself"
        )
    
    new_report = ReportService.create_report(db, report_data)
    if not new_report:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not create report. Pet might not exist."
        )
    
    return new_report

@router.get("/stats")
async def get_reports_stats(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get reports statistics"""
    stats = ReportService.get_reports_stats(db)
    return stats

@router.get("/generate-id")
async def generate_report_id(current_user: User = Depends(get_current_active_user)):
    """Generate a unique report ID"""
    report_id = ReportService.generate_report_id()
    return {"id": report_id}

@router.get("/", response_model=List[ReportResponse])
async def get_all_reports(
    skip: int = 0,
    limit: int = 100,
    report_type: Optional[int] = Query(None, description="Filter by report type (1=lost, 2=found, 3=adoption)"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get all reports with optional type filter"""
    
    if report_type:
        reports = ReportService.get_reports_by_type(db, report_type, skip, limit)
    else:
        reports = ReportService.get_all_reports(db, skip, limit)
    
    return reports

@router.get("/user/{user_id}")
async def get_user_reports(
    user_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get all reports by a specific user with expanded info"""
    reports = ReportService.get_user_reports(db, user_id)
    return reports

@router.get("/my-reports")
async def get_my_reports(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get all reports by current user with expanded info"""
    reports = ReportService.get_user_reports(db, current_user.id)
    return reports

@router.get("/{report_id}")
async def get_report(
    report_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get report by ID with expanded pet and user info"""
    report = ReportService.get_report_by_id(db, report_id)
    if not report:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Report not found"
        )
    return report

@router.put("/{report_id}", response_model=ReportResponse)
async def update_report(
    report_id: str,
    report_data: ReportUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Update report information (only by owner)"""
    updated_report = ReportService.update_report(db, report_id, report_data, current_user.id)
    if not updated_report:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Report not found or you don't have permission to update it"
        )
    return updated_report

@router.delete("/{report_id}")
async def delete_report(
    report_id: str,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Delete report (only by owner)"""
    success = ReportService.delete_report(db, report_id, current_user.id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Report not found or you don't have permission to delete it"
        )
    return {"message": "Report deleted successfully"}