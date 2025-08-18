import os
from langchain_openai import OpenAIEmbeddings
from qdrant_client import QdrantClient
from qdrant_client.http.models import Distance, VectorParams, PointStruct
from dotenv import load_dotenv
import json

load_dotenv()

# Configure OpenAI API
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Configure Qdrant
QDRANT_URL = os.getenv("QDRANT_URL", "localhost")
QDRANT_PORT = int(os.getenv("QDRANT_PORT", 6333))
COLLECTION_NAME = "legal_documents"
VECTOR_SIZE = 1536  # For text-embedding-3-small

# Initialize clients
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small",
    openai_api_key=OPENAI_API_KEY
)

qdrant_client = QdrantClient(url=QDRANT_URL, port=QDRANT_PORT)

# Create collection if it doesn't exist
def ensure_collection_exists():
    collections = qdrant_client.get_collections().collections
    collection_names = [collection.name for collection in collections]
    
    if COLLECTION_NAME not in collection_names:
        qdrant_client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(size=VECTOR_SIZE, distance=Distance.COSINE)
        )

# Create and store embeddings
def create_embeddings(text, document_id, chunk_index):
    ensure_collection_exists()
    
    # Create embedding
    embedding = embeddings.embed_query(text)
    
    # Store in Qdrant
    qdrant_client.upsert(
        collection_name=COLLECTION_NAME,
        points=[
            PointStruct(
                id=f"{document_id}_{chunk_index}",
                vector=embedding,
                payload={
                    "document_id": document_id,
                    "chunk_index": chunk_index,
                    "text_chunk": text
                }
            )
        ]
    )
    
    return embedding

# Search for similar documents
def search_similar_documents(query, limit=5):
    ensure_collection_exists()
    
    # Create embedding for query
    query_embedding = embeddings.embed_query(query)
    
    # Search in Qdrant
    search_results = qdrant_client.search(
        collection_name=COLLECTION_NAME,
        query_vector=query_embedding,
        limit=limit
    )
    
    # Format results
    results = []
    for result in search_results:
        document_id = result.payload["document_id"]
        chunk_index = result.payload["chunk_index"]
        text_chunk = result.payload["text_chunk"]
        
        results.append({
            "document_id": document_id,
            "chunk_index": chunk_index,
            "text_chunk": text_chunk,
            "score": result.score
        })
    
    return results
