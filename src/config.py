import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

TOP_K = 3
CHUNK_SIZE = 500
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
ESCALATION_THRESHOLD = 0.40