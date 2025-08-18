from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    user_id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    password_hash = Column(String)
    role = Column(String)  # admin, paralegal, associate, etc.
    created_at = Column(DateTime, default=datetime.utcnow)

class Document(Base):
    __tablename__ = "documents"
    
    document_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"))
    title = Column(String)
    file_path = Column(String)  # S3 URL
    upload_date = Column(DateTime, default=datetime.utcnow)
    case_number = Column(String, index=True)
    client_name = Column(String, index=True)
    location = Column(String)
    judge_name = Column(String)
    summary = Column(Text, nullable=True)

class DocumentEmbedding(Base):
    __tablename__ = "document_embeddings"
    
    embedding_id = Column(Integer, primary_key=True, index=True)
    document_id = Column(Integer, ForeignKey("documents.document_id"))
    chunk_index = Column(Integer)
    text_chunk = Column(Text)
    # Note: The actual embedding vector is stored in a vector DB (Qdrant)

class ActivityLog(Base):
    __tablename__ = "activity_logs"
    
    log_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"))
    action_type = Column(String)  # upload, search, view, summarize
    timestamp = Column(DateTime, default=datetime.utcnow)
    details = Column(JSON)  # Additional info about action
