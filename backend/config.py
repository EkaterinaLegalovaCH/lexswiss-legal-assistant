import os
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())

# Paths
CHROMA_DB_PATH = "./chroma_db"
DATA_PATH = "./data/or_chunks.json"

# Groq settings
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = "llama-3.3-70b-versatile"

# ChromaDB collection name
COLLECTION_NAME = "swiss_law_or"
