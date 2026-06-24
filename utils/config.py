"""Central configuration - all tuneable knobs live here."""

import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# ── Paths ──────────────────────────────────────────────────────────────────────
BASE_DIR: Path = Path(__file__).parent.parent
DATA_DIR: Path = BASE_DIR / "data"
POLICIES_DIR: Path = DATA_DIR / "policies"
INDEX_DIR: Path = DATA_DIR / "faiss_index"

# ── Embeddings ─────────────────────────────────────────────────────────────────
EMBEDDING_MODEL: str = "all-MiniLM-L6-v2"  # 80 MB, 384-dim, runs fully locally
EMBEDDING_DIM: int = 384

# ── Chunking ──────────────────────────────────────────────────────────────────
# 1000-char chunks ~200-250 words, captures a complete policy paragraph.
# 150-char overlap keeps cross-boundary sentences intact.
CHUNK_SIZE: int = 1000
CHUNK_OVERLAP: int = 150

# ── Retrieval ─────────────────────────────────────────────────────────────────
TOP_K: int = 5                       # chunks returned per query
SIMILARITY_THRESHOLD: float = 0.25   # minimum cosine score to include a chunk

# ── LLM  (Ollama - fully local, no API key required) ──────────────────────────
OLLAMA_BASE_URL: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
LLM_MODEL: str = os.getenv("OLLAMA_MODEL", "llama3:latest")
LLM_TEMPERATURE: float = 0.1         # low temp = deterministic, policy-grounded
LLM_MAX_TOKENS: int = 1024

# ── Compliance ────────────────────────────────────────────────────────────────
MAX_COMPLIANCE_RETRIES: int = 2
