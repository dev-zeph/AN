import os
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create FastAPI app
app = FastAPI(
    title="AN. Zeph and Associates - Legal Document Search API",
    description="API for uploading, searching, and summarizing legal documents",
    version="0.1.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Import routers
from routes import auth, upload, search, summarize

# Include routers
app.include_router(auth.router, prefix="/api", tags=["Authentication"])
app.include_router(upload.router, prefix="/api", tags=["Document Upload"])
app.include_router(search.router, prefix="/api", tags=["Document Search"])
app.include_router(summarize.router, prefix="/api", tags=["Document Summarization"])

@app.get("/", tags=["Root"])
async def read_root():
    return {"message": "Welcome to AN. Zeph and Associates Legal Document Search API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
