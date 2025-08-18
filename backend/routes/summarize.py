from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from models.database import get_db
from models.schema import User, Document, ActivityLog
from routes.auth import get_current_user
from pydantic import BaseModel
import os
import boto3
from utils.summarizer import generate_summary
import tempfile

router = APIRouter()

# Configure S3 client
s3_client = boto3.client(
    's3',
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY")
)
BUCKET_NAME = os.getenv("S3_BUCKET_NAME")

class SummaryResponse(BaseModel):
    document_id: int
    title: str
    summary: str

@router.get("/summarize/{document_id}", response_model=SummaryResponse)
async def summarize_document(
    document_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Get document
    document = db.query(Document).filter(Document.document_id == document_id).first()
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )
    
    # Check if summary already exists
    if document.summary:
        return {
            "document_id": document.document_id,
            "title": document.title,
            "summary": document.summary
        }
    
    try:
        # Extract S3 key from URL
        s3_url = document.file_path
        s3_key = s3_url.replace(f"https://{BUCKET_NAME}.s3.amazonaws.com/", "")
        
        # Download file from S3
        with tempfile.NamedTemporaryFile(delete=False) as temp_file:
            s3_client.download_file(BUCKET_NAME, s3_key, temp_file.name)
            temp_file_path = temp_file.name
        
        # Generate summary
        summary = generate_summary(temp_file_path)
        
        # Update document with summary
        document.summary = summary
        db.commit()
        
        # Log summarization activity
        activity_log = ActivityLog(
            user_id=current_user.user_id,
            action_type="summarize",
            details={
                "document_id": document.document_id,
                "title": document.title
            }
        )
        db.add(activity_log)
        db.commit()
        
        # Clean up
        os.remove(temp_file_path)
        
        return {
            "document_id": document.document_id,
            "title": document.title,
            "summary": summary
        }
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate summary: {str(e)}"
        )
