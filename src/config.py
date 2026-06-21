import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Gemini API Key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Debug (remove after testing)
print("====================================")
print("Configuration Loaded")
print("GEMINI_API_KEY Found :", GEMINI_API_KEY is not None)

if GEMINI_API_KEY:
    print("API Key Prefix :", GEMINI_API_KEY[:10] + "...")
else:
    print("API Key is NOT loaded!")

print("====================================")

# ChromaDB Storage Path
CHROMA_DB_PATH = "./chroma_db"

# Text Splitting Configuration
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

# Retrieval Configuration
TOP_K = 3

# Escalation Threshold
CONFIDENCE_THRESHOLD = 0.40