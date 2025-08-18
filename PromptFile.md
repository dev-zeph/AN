Blueprint for AI-Powered Internal Legal Document Search and Summarization System
1. Project Overview
1.1 Purpose
This project aims to develop an AI-enhanced internal search and summarization platform for a Nigerian law firm (AN. Zeph and Associates). The system will allow staff to upload, search, retrieve, and summarize legal documents using natural language queries. This is a staff-facing tool to increase productivity, accuracy, and speed when dealing with case files and legal documentation.
1.2 Core Features
•	Secure login-based access for staff
•	Upload and storage of legal documents (PDF, DOCX, TXT)
•	Metadata tagging (case number, client name, judge, location, ruling, etc.)
•	Semantic search using natural language
•	Display top 5 most relevant documents
•	Document preview and download
•	AI-generated summary of retrieved documents
1.3 Technologies Involved
•	Frontend: React (or Next.js), TailwindCSS, shadcn/ui
•	Backend: FastAPI or Node.js (Express), LangChain for orchestration
•	Database: PostgreSQL for metadata, vector database (e.g., Qdrant, Pinecone, Weaviate) for embeddings
•	Authentication: Firebase Auth, Clerk, or Auth0
•	Storage: AWS S3 or Firebase Storage for documents
•	AI Services: OpenAI API (for embeddings and summarization)
•	Hosting: Vercel for frontend, Render/Fly.io/Heroku for backend
•	Logging & Monitoring: LogRocket, Sentry, or self-logging to a Postgres audit table
 
2. Backend System Architecture
2.1 High-Level Architecture
User -> React Frontend -> FastAPI Backend
     -> PostgreSQL (metadata) & S3 (document storage)
     -> LangChain + OpenAI Embedding
     -> Vector DB (e.g., Qdrant)
     -> OpenAI Summary API
 
3. Database Schema
3.1 Tables
users
•	user_id (PK)
•	email
•	password_hash
•	role (admin, paralegal, associate, etc.)
•	created_at
documents
•	document_id (PK)
•	user_id (FK → users.user_id)
•	title
•	file_path (S3 URL)
•	upload_date
•	case_number
•	client_name
•	location
•	judge_name
•	summary (optional)
document_embeddings
•	embedding_id (PK)
•	document_id (FK → documents.document_id)
•	chunk_index
•	text_chunk
•	embedding_vector (stored in vector DB)
activity_logs
•	log_id (PK)
•	user_id (FK → users.user_id)
•	action_type (upload, search, view, summarize)
•	timestamp
•	details (JSON: additional info about action)
 
4. Key Processes & Tools
4.1 Document Upload Flow
1.	User logs in
2.	User uploads document via frontend UI
3.	Backend saves the file to S3
4.	Metadata is extracted using PyMuPDF or Textract (if PDF)
5.	Document stored in documents table
6.	Document is split into chunks (300-500 tokens)
7.	Embeddings created using OpenAI’s text-embedding-3-small
8.	Embeddings stored in a vector database (Qdrant)
4.2 Search Flow
1.	User types a natural language query
2.	Backend gets OpenAI embedding of query
3.	Vector DB returns top 5 similar document chunks
4.	Backend queries metadata of those document_id
5.	UI displays titles, metadata, and download buttons
4.3 Summarization Flow
1.	User clicks “Summarize” on a document
2.	Backend retrieves full content from S3
3.	LangChain or direct OpenAI API used for summarization
4.	Summary is saved in the documents table
4.4 Top Hits Feature
•	Search endpoint returns a ranked list of top 5 document matches based on similarity score
4.5 Activity Tracking
•	Every action (search, upload, summary request) logs a row in activity_logs
 
5. Development Workflow
5.1 Initial Setup
•	Setup GitHub repo
•	Create React app with Tailwind and shadcn/ui
•	Setup FastAPI backend with routes
•	Create PostgreSQL schema and connect to backend
•	Integrate AWS S3 for file storage
•	Setup OpenAI API key
•	Choose vector DB (local Qdrant or hosted Pinecone)
5.2 Modular Implementation Steps
Phase 1: Authentication
•	Firebase Auth or Clerk setup
•	Protect frontend routes
•	Backend user auth validation via token
Phase 2: Document Upload
•	Create upload UI
•	Accept PDF/DOCX
•	Store metadata in DB, store file in S3
•	Add document parsing logic (PyMuPDF, pdfplumber, etc.)
•	Create and store embeddings
Phase 3: Search System
•	Create search input UI
•	Backend receives query, generates embedding
•	Query vector DB for top matches
•	Return metadata to frontend
Phase 4: Summarization
•	Create summary button per document result
•	Trigger OpenAI GPT call (LangChain or direct)
•	Display and save the summary
Phase 5: Logging
•	Create activity logging logic
•	Log every interaction to the activity_logs table
 
6. Testing and QA
6.1 Unit Tests
•	Backend route tests (upload, search, summarize)
•	Authentication tests
•	DB schema constraints
6.2 Integration Tests
•	Upload and search full cycle
•	Embedding creation
•	Summary accuracy
6.3 Manual Testing
•	Browser testing for UI
•	S3 upload correctness
•	Edge case: corrupted files, large files, no match, etc.
 
7. Suggested Platforms and Tools
7.1 Vector DBs
•	Qdrant (self-host or free cloud tier)
•	Pinecone (paid tiers)
•	Weaviate
7.2 Embedding and Summarization
•	OpenAI API (text-embedding-3-small, gpt-4o)
•	LangChain (Python orchestration framework)
7.3 File Storage
•	AWS S3
•	Firebase Storage (if using Firebase Auth)
7.4 Frontend UI
•	React + shadcn/ui + TailwindCSS
7.5 Backend
•	FastAPI (preferred for ML integration) or Express.js
7.6 DevOps & Hosting
•	Vercel (frontend)
•	Render/Fly.io (backend)
•	Supabase (can be used for Postgres + Auth + Storage)
 
8. Activity Log System (Developer Focused)
Maintain an activity.json file updated after every dev action:
[
  {
    "timestamp": "2025-08-04T10:00:00Z",
    "task": "Implemented /upload endpoint",
    "files_modified": ["upload.py", "models.py"],
    "summary": "Created upload logic and integrated S3 + metadata DB storage"
  }
]
This ensures:
•	Easy collaboration
•	Better context retention for debugging
•	Seamless handover to new developers
 
9. Project Structure Example
project-root/
├── backend/
│   ├── main.py (FastAPI entry)
│   ├── routes/
│   │   ├── upload.py
│   │   ├── search.py
│   │   └── summarize.py
│   ├── models/
│   │   └── schema.py
│   ├── utils/
│   │   └── parser.py, embeddings.py
│   └── activity.json
├── frontend/
│   ├── pages/
│   ├── components/
│   └── styles/
├── schema.sql
├── README.md
└── .env
 
10. Final Notes
•	Security: Restrict upload/search only to staff (RBAC via roles)
•	Document encryption in transit and rest (SSL, S3 encryption)
•	Rate limit summarization endpoint (OpenAI cost control)
•	Admin dashboard for managing users and monitoring logs
•	Consider adding feedback on search quality
 
This blueprint should serve as a foundation for developing and scaling the application. It is designed to be modular, secure, and extensible as the law firm’s needs evolve. All future work should build from this spec with activity.json used as the log of record.
 

