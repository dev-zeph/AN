from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from models.database import get_db
from models.schema import User, Document, ActivityLog
from routes.auth import get_current_user
from pydantic import BaseModel
from typing import List, Optional
from utils.embeddings import search_similar_documents
import json

router = APIRouter()

class SearchQuery(BaseModel):
    query: str
    limit: Optional[int] = 5

class DocumentResult(BaseModel):
    document_id: int
    title: str
    case_number: str
    client_name: str
    location: Optional[str]
    judge_name: Optional[str]
    upload_date: str
    similarity_score: float
    text_preview: str
    
@router.post("/search", response_model=List[DocumentResult])
async def search_documents(
    search_query: SearchQuery,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        # Get similar documents from vector DB
        similar_docs = search_similar_documents(search_query.query, search_query.limit)
        
        # Format results
        results = []
        for doc in similar_docs:
            document_id = doc["document_id"]
            document = db.query(Document).filter(Document.document_id == document_id).first()
            
            if document:
                result = DocumentResult(
                    document_id=document.document_id,
                    title=document.title,
                    case_number=document.case_number,
                    client_name=document.client_name,
                    location=document.location,
                    judge_name=document.judge_name,
                    upload_date=document.upload_date.strftime("%Y-%m-%d"),
                    similarity_score=doc["score"],
                    text_preview=doc["text_chunk"][:200] + "..." if len(doc["text_chunk"]) > 200 else doc["text_chunk"]
                )
                results.append(result)
        
        # Log search activity
        activity_log = ActivityLog(
            user_id=current_user.user_id,
            action_type="search",
            details={
                "query": search_query.query,
                "num_results": len(results)
            }
        )
        db.add(activity_log)
        db.commit()
        
        return results
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Search failed: {str(e)}"
        )
