import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parents[1]
VECTOR_DB_DIR = BASE_DIR / "vector_db"
PDF_DIR = BASE_DIR / "downloaded_pdfs"

SPRINGER_API_KEY = os.getenv("SPRINGER_API_KEY", "")
LLM_MODEL = os.getenv("LLM_MODEL", "TinyLlama/TinyLlama-1.1B-Chat-v1.0")
PAPER_LIMIT = int(os.getenv("PAPER_LIMIT", "20"))
TOP_PAPERS = int(os.getenv("TOP_PAPERS", "3"))
TOP_CHUNKS = int(os.getenv("TOP_CHUNKS", "5"))

PDF_DIR.mkdir(parents=True, exist_ok=True)
VECTOR_DB_DIR.mkdir(parents=True, exist_ok=True)
