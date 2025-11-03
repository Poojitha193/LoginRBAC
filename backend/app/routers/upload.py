from fastapi import APIRouter, Depends, UploadFile, File, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.auth import get_current_active_user
from app.models import User, UserRole
from typing import Dict, Any
import pandas as pd
from io import BytesIO

router = APIRouter(prefix="/api/upload", tags=["file-upload"])

@router.post("/excel")
async def upload_excel(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> Dict[str, Any]:
    """
    Upload and validate Excel file
    Only Account Managers can upload files
    """
    # Check if user has permission
    if current_user.role != UserRole.ACCOUNT_MANAGER:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only finance team members can upload files"
        )
    
    # Validate file type
    if not file.filename.endswith(('.xlsx', '.xls')):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only Excel files (.xlsx, .xls) are allowed"
        )
    
    try:
        # Read Excel file
        contents = await file.read()
        df = pd.read_excel(BytesIO(contents))
        
        # Get basic file info and preview
        preview = {
            "total_rows": len(df),
            "columns": df.columns.tolist(),
            "preview_rows": df.head(5).to_dict('records'),
        }
        
        return {
            "message": "File uploaded successfully",
            "filename": file.filename,
            "preview": preview
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Error processing file: {str(e)}"
        )