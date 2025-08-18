from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from models.database import get_db
from models.schema import User, Document, DocumentEmbedding, ActivityLog
from routes.auth import get_current_user
from typing import List, Optional
import os
import boto3
from datetime import datetime
import json
import fitz  # PyMuPDF
from utils.embeddings import create_embeddings, store_embeddings_in_qdrant
import uuid

router = APIRouter()

# Configure S3 client
s3_client = boto3.client(
    's3',
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY")
)
BUCKET_NAME = os.getenv("S3_BUCKET_NAME")

# Model for document metadata
class DocumentMetadata(BaseModel):
    title: str
    case_number: str
    client_name: str
    location: Optional[str] = None
    judge_name: Optional[str] = None

@router.post("/upload", status_code=status.HTTP_201_CREATED)
async def upload_document(
    file: UploadFile = File(...),
    title: str = Form(...),
    case_number: str = Form(...),
    client_name: str = Form(...),
    location: str = Form(None),
    judge_name: str = Form(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Validate file extension
    allowed_extensions = ["pdf", "docx", "txt"]
    file_extension = file.filename.split(".")[-1].lower()
    
    if file_extension not in allowed_extensions:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File format not supported. Allowed formats: {', '.join(allowed_extensions)}"
        )
    
    try:
        # Save file temporarily
        temp_file_path = f"/tmp/{uuid.uuid4()}.{file_extension}"
        with open(temp_file_path, "wb") as buffer:
            contents = await file.read()
            buffer.write(contents)
        
        # Upload to S3
        s3_key = f"{current_user.user_id}/{datetime.now().strftime('%Y%m%d%H%M%S')}_{file.filename}"
        s3_client.upload_file(temp_file_path, BUCKET_NAME, s3_key)
        s3_url = f"https://{BUCKET_NAME}.s3.amazonaws.com/{s3_key}"
        
        # Create document record in database
        new_document = Document(
            user_id=current_user.user_id,
            title=title,
            file_path=s3_url,
            case_number=case_number,
            client_name=client_name,
            location=location,
            judge_name=judge_name
        )
        
        db.add(new_document)
        db.commit()
        db.refresh(new_document)
        
        # Extract text and create embeddings
        text = ""
        if file_extension == "pdf":
            doc = fitz.open(temp_file_path)
            for page in doc:
                text += page.get_text()
            doc.close()
        elif file_extension == "docx":
            # Use a docx parser like python-docx here
            pass
        elif file_extension == "txt":
            with open(temp_file_path, "r") as f:
                text = f.read()
        
        # Create text chunks
        chunk_size = 500  # tokens approximately
        text_chunks = []
        
        # Simple chunking by paragraphs and length (can be improved)
        paragraphs = text.split("\n\n")
        current_chunk = ""
        
        for paragraph in paragraphs:
            if len(current_chunk) + len(paragraph) < chunk_size:
                current_chunk += paragraph + "\n\n"
            else:
                text_chunks.append(current_chunk)
                current_chunk = paragraph + "\n\n"
        
        if current_chunk:
            text_chunks.append(current_chunk)
        
        # Create embeddings and store in vector DB
        for i, chunk in enumerate(text_chunks):
            # Store chunk in PostgreSQL
            embedding_record = DocumentEmbedding(
                document_id=new_document.document_id,
                chunk_index=i,
                text_chunk=chunk
            )
            db.add(embedding_record)
            
            # Create embedding and store in Qdrant
            create_embeddings(chunk, new_document.document_id, i)
        
        db.commit()
        
        # Log activity
        activity_log = ActivityLog(
            user_id=current_user.user_id,
            action_type="upload",
            details={
                "document_id": new_document.document_id,
                "title": title,
                "filename": file.filename
            }
        )
        db.add(activity_log)
        db.commit()
        
        # Remove temp file
        os.remove(temp_file_path)
        
        return {
            "message": "Document uploaded successfully",
            "document_id": new_document.document_id
        }
        
    except Exception as e:
        # Cleanup on error
        if os.path.exists(temp_file_path):
            os.remove(temp_file_path)
        
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to upload document: {str(e)}"
        )
