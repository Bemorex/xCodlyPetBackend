from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from typing import List, Optional
import os

from services.upload_service import UploadService
from auth.auth_utils import get_current_active_user
from models.user import User

router = APIRouter(prefix="/upload", tags=["File Upload"])

@router.post("/image")
async def upload_single_image(
    file: UploadFile = File(...),
    folder: str = Form("general"),
    current_user: User = Depends(get_current_active_user)
):
    """Upload a single image"""
    
    if not folder.isalnum() or len(folder) > 20:
        folder = "general"
    
    image_url = await UploadService.upload_single_image(file, folder)
    
    return {
        "message": "Image uploaded successfully",
        "url": image_url,
        "filename": file.filename
    }

@router.post("/images")
async def upload_multiple_images(
    files: List[UploadFile] = File(...),
    folder: str = Form("general"),
    current_user: User = Depends(get_current_active_user)
):
    """Upload multiple images (max 10)"""
    
    if not folder.isalnum() or len(folder) > 20:
        folder = "general"
    
    image_urls = await UploadService.upload_multiple_images(files, folder)
    
    return {
        "message": f"Uploaded {len(image_urls)} images successfully",
        "urls": image_urls,
        "count": len(image_urls)
    }

@router.post("/pet-images")
async def upload_pet_images(
    files: List[UploadFile] = File(...),
    current_user: User = Depends(get_current_active_user)
):
    """Upload images specifically for pets"""
    
    image_urls = await UploadService.upload_multiple_images(files, "pets")
    
    return {
        "message": f"Uploaded {len(image_urls)} pet images successfully",
        "urls": image_urls,
        "count": len(image_urls)
    }

@router.post("/report-images")
async def upload_report_images(
    files: List[UploadFile] = File(...),
    current_user: User = Depends(get_current_active_user)
):
    """Upload images specifically for reports"""
    
    image_urls = await UploadService.upload_multiple_images(files, "reports")
    
    return {
        "message": f"Uploaded {len(image_urls)} report images successfully",
        "urls": image_urls,
        "count": len(image_urls)
    }

@router.post("/profile-image")
async def upload_profile_image(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_active_user)
):
    """Upload profile image for user"""
    
    image_url = await UploadService.upload_single_image(file, "profiles")
    
    return {
        "message": "Profile image uploaded successfully",
        "url": image_url,
        "filename": file.filename
    }

@router.delete("/image")
async def delete_image(
    image_url: str,
    current_user: User = Depends(get_current_active_user)
):
    """Delete a single image"""
    
    success = UploadService.delete_image(image_url)
    
    if success:
        return {"message": "Image deleted successfully"}
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Image not found or could not be deleted"
        )

@router.delete("/images")
async def delete_multiple_images(
    image_urls: List[str],
    current_user: User = Depends(get_current_active_user)
):
    """Delete multiple images"""
    
    results = UploadService.delete_multiple_images(image_urls)
    
    return {
        "message": f"Deleted {results['deleted']} images, {results['failed']} failed",
        "deleted": results["deleted"],
        "failed": results["failed"]
    }

@router.get("/image/info")
async def get_image_info(
    image_url: str,
    current_user: User = Depends(get_current_active_user)
):
    """Get information about an image"""
    
    info = UploadService.get_image_info(image_url)
    
    if info:
        return info
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Image not found"
        )

@router.get("/health")
async def upload_health_check():
    """Health check for upload service"""
    
    upload_dir = "uploads"
    
    return {
        "status": "healthy",
        "upload_directory_exists": os.path.exists(upload_dir),
        "allowed_extensions": list(UploadService.ALLOWED_EXTENSIONS),
        "max_file_size_mb": UploadService.MAX_FILE_SIZE / (1024 * 1024)
    }