# AN. Zeph and Associates - Legal Document Search System

This project is an AI-powered internal search and summarization platform for a Nigerian law firm. The system allows staff to upload, search, retrieve, and summarize legal documents using natural language queries.

## Project Structure

```
project-root/
├── backend/
│   ├── main.py (FastAPI entry)
│   ├── models/
│   │   ├── database.py
│   │   └── schema.py
│   ├── routes/
│   │   ├── auth.py
│   │   ├── search.py
│   │   ├── summarize.py
│   │   └── upload.py
│   ├── utils/
│   │   ├── embeddings.py
│   │   └── summarizer.py
│   ├── activity.json
│   └── .env
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   └── DocumentUpload.js
│   │   ├── pages/
│   │   │   ├── Login.js
│   │   │   └── Dashboard.js
│   │   ├── services/
│   │   │   └── api.js
│   │   └── App.js
│   └── package.json
├── activity.json
└── README.md
```

## Prerequisites

### Backend

- Python 3.9+
- PostgreSQL
- Qdrant (Vector Database)
- OpenAI API key
- AWS S3 account (for document storage)

### Frontend

- Node.js 16+
- NPM or Yarn

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
   ```
   cd backend
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Windows:
     ```
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```
     source venv/bin/activate
     ```

4. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

5. Create a `.env` file in the backend directory with the following variables:
   ```
   DATABASE_URL=postgresql://username:password@localhost/legal_docs
   OPENAI_API_KEY=your_openai_api_key
   AWS_ACCESS_KEY_ID=your_aws_access_key
   AWS_SECRET_ACCESS_KEY=your_aws_secret_key
   S3_BUCKET_NAME=your_s3_bucket_name
   SECRET_KEY=your_jwt_secret_key
   QDRANT_URL=localhost
   QDRANT_PORT=6333
   ```

6. Create the PostgreSQL database:
   ```
   createdb legal_docs
   ```

7. Initialize the database schema:
   ```
   python -c "from models.database import engine; from models.schema import Base; Base.metadata.create_all(bind=engine)"
   ```

8. Start the backend server:
   ```
   uvicorn main:app --reload
   ```

### Frontend Setup

1. Navigate to the frontend directory:
   ```
   cd frontend
   ```

2. Install the required packages:
   ```
   npm install
   ```

3. Start the frontend development server:
   ```
   npm start
   ```

The application uses Carbon Design System from IBM for a consistent and professional user interface. The components follow IBM's design language and accessibility standards.

## Usage

1. Open your browser and navigate to `http://localhost:3000`
2. Log in with your credentials
3. Use the search bar to find documents using natural language queries
4. Upload new documents with metadata
5. View and summarize documents

## Development Workflow

1. Make changes to the code
2. Update the `activity.json` file with your changes
3. Test your changes
4. Commit your changes to the repository

## Features

- Secure login-based access for staff
- Upload and storage of legal documents (PDF, DOCX, TXT)
- Metadata tagging (case number, client name, judge, location, ruling, etc.)
- Semantic search using natural language
- Display top 5 most relevant documents
- Document preview and download
- AI-generated summary of retrieved documents