import os
import uuid
import aiofiles
from typing import List, Optional
from fastapi import UploadFile, HTTPException, status
from PIL import Image
import io

class UploadService:
    
    ALLOWED_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.gif', '.webp'}
    MAX_FILE_SIZE = 10 * 1024 * 1024 
    UPLOAD_DIR = "uploads"
    
    SIZES = {
        'thumbnail': (150, 150),
        'small': (300, 300),
        'medium': (600, 600),
        'large': (1200, 1200)
    }
    
    @classmethod
    def _get_file_extension(cls, filename: str) -> str:
        """Get file extension from filename"""
        return os.path.splitext(filename.lower())[1]
    
    @classmethod
    def _validate_file(cls, file: UploadFile) -> bool:
        """Validate file type and size"""
        ext = cls._get_file_extension(file.filename)
        if ext not in cls.ALLOWED_EXTENSIONS:
            return False
        
        if hasattr(file, 'size') and file.size > cls.MAX_FILE_SIZE:
            return False
        
        return True
    
    @classmethod
    def _generate_filename(cls, original_filename: str) -> str:
        """Generate unique filename"""
        ext = cls._get_file_extension(original_filename)
        unique_id = str(uuid.uuid4())
        return f"{unique_id}{ext}"
    
    @classmethod
    async def _optimize_image(cls, image_data: bytes, size: tuple) -> bytes:
        """Optimize image size and quality"""
        try:
            image = Image.open(io.BytesIO(image_data))
            
            if image.mode in ('RGBA', 'P'):
                background = Image.new('RGB', image.size, (255, 255, 255))
                if image.mode == 'P':
                    image = image.convert('RGBA')
                background.paste(image, mask=image.split()[-1] if image.mode == 'RGBA' else None)
                image = background
            
            image.thumbnail(size, Image.Resampling.LANCZOS)
            
            output = io.BytesIO()
            image.save(output, format='JPEG', quality=85, optimize=True)
            return output.getvalue()
            
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Error processing image: {str(e)}"
            )
    
    @classmethod
    async def upload_single_image(cls, file: UploadFile, folder: str = "general") -> str:
        """Upload a single image and return URL"""
        
        if not cls._validate_file(file):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid file type or size. Allowed: jpg, jpeg, png, gif, webp. Max size: 10MB"
            )
        
        try:
            upload_path = os.path.join(cls.UPLOAD_DIR, folder)
            os.makedirs(upload_path, exist_ok=True)
            
            filename = cls._generate_filename(file.filename)
            file_path = os.path.join(upload_path, filename)
            
            file_data = await file.read()
            
            if len(file_data) > cls.MAX_FILE_SIZE:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="File size exceeds 10MB limit"
                )
            
            optimized_data = await cls._optimize_image(file_data, cls.SIZES['large'])
            
            async with aiofiles.open(file_path, 'wb') as f:
                await f.write(optimized_data)
            
            return f"/uploads/{folder}/{filename}"
            
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Error uploading file: {str(e)}"
            )
    
    @classmethod
    async def upload_multiple_images(cls, files: List[UploadFile], folder: str = "general") -> List[str]:
        """Upload multiple images and return list of URLs"""
        
        if len(files) > 10:  
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Maximum 10 files allowed per upload"
            )
        
        urls = []
        for file in files:
            url = await cls.upload_single_image(file, folder)
            urls.append(url)
        
        return urls
    
    @classmethod
    def delete_image(cls, image_url: str) -> bool:
        """Delete an image file"""
        try:
            if image_url.startswith('/uploads/'):
                file_path = image_url[1:] 
                full_path = os.path.join(os.getcwd(), file_path)
                
                if os.path.exists(full_path):
                    os.remove(full_path)
                    return True
            
            return False
            
        except Exception:
            return False
    
    @classmethod
    def delete_multiple_images(cls, image_urls: List[str]) -> dict:
        """Delete multiple image files"""
        results = {"deleted": 0, "failed": 0}
        
        for url in image_urls:
            if cls.delete_image(url):
                results["deleted"] += 1
            else:
                results["failed"] += 1
        
        return results
    
    @classmethod
    def get_image_info(cls, image_url: str) -> Optional[dict]:
        """Get image information"""
        try:
            if image_url.startswith('/uploads/'):
                file_path = image_url[1:] 
                full_path = os.path.join(os.getcwd(), file_path)
                
                if os.path.exists(full_path):
                    stat = os.stat(full_path)
                    
                    try:
                        with Image.open(full_path) as img:
                            width, height = img.size
                    except:
                        width, height = None, None
                    
                    return {
                        "url": image_url,
                        "size": stat.st_size,
                        "width": width,
                        "height": height,
                        "created": stat.st_ctime
                    }
            
            return None
            
        except Exception:
            return None