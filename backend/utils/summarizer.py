import os
from langchain.chains.summarize import load_summarize_chain
from langchain_openai import ChatOpenAI
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.docstore.document import Document as LangChainDocument
import fitz  # PyMuPDF
from dotenv import load_dotenv

load_dotenv()

# Configure OpenAI API
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Initialize LLM
llm = ChatOpenAI(
    temperature=0,
    model="gpt-4o",
    openai_api_key=OPENAI_API_KEY
)

def extract_text_from_file(file_path):
    """Extract text from a file (PDF, DOCX, TXT)"""
    file_extension = file_path.split(".")[-1].lower()
    
    if file_extension == "pdf":
        doc = fitz.open(file_path)
        text = ""
        for page in doc:
            text += page.get_text()
        doc.close()
        return text
    
    elif file_extension == "docx":
        # Use a docx parser like python-docx here
        pass
    
    elif file_extension == "txt":
        with open(file_path, "r") as f:
            return f.read()
    
    return ""

def generate_summary(file_path, max_length=4000):
    """Generate a summary of a document using OpenAI"""
    # Extract text
    text = extract_text_from_file(file_path)
    
    # Create a text splitter
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=2000,
        chunk_overlap=200,
        separators=["\n\n", "\n", " ", ""]
    )
    
    # Split the text
    texts = text_splitter.split_text(text)
    
    # Create documents for the chain
    docs = [LangChainDocument(page_content=t) for t in texts]
    
    # Load the chain
    chain = load_summarize_chain(
        llm,
        chain_type="map_reduce",
        verbose=True
    )
    
    # Generate summary
    summary = chain.run(docs)
    
    return summary
