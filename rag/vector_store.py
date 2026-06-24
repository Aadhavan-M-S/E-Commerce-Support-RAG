"""
FAISS-backed vector store.

Index type: IndexFlatIP (exact inner-product search on L2-normalised vectors
= cosine similarity).  No approximation is needed at 30-document / ~800-chunk
scale; IndexFlatIP guarantees exact nearest-neighbour results.

Persisted artefacts (written to DATA_DIR/faiss_index/):
  index.faiss   – binary FAISS index
  metadata.json – parallel list of chunk dicts (text, doc_id, section_id, …)
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import List, Tuple

import faiss
import numpy as np

sys.path.insert(0, str(Path(__file__).parent.parent))

from utils.config import EMBEDDING_DIM, INDEX_DIR
from utils.logger import get_logger

log = get_logger("rag.vector_store")

_INDEX_PATH = INDEX_DIR / "index.faiss"
_META_PATH = INDEX_DIR / "metadata.json"


# ── Build ──────────────────────────────────────────────────────────────────────

def build_index(chunks: List[dict], vectors: np.ndarray) -> None:
    """
    Create a new FAISS index from pre-embedded chunks and persist to disk.

    Parameters
    ----------
    chunks  : list of chunk dicts (from document_loader)
    vectors : float32 ndarray of shape (len(chunks), EMBEDDING_DIM),
              already L2-normalised
    """
    assert len(chunks) == len(vectors), "chunks and vectors must be same length"

    INDEX_DIR.mkdir(parents=True, exist_ok=True)

    index = faiss.IndexFlatIP(EMBEDDING_DIM)
    index.add(vectors)

    faiss.write_index(index, str(_INDEX_PATH))

    with open(_META_PATH, "w", encoding="utf-8") as f:
        json.dump(chunks, f, ensure_ascii=False)

    log.info(
        "FAISS index built: %d vectors, dim=%d -> %s",
        index.ntotal, EMBEDDING_DIM, INDEX_DIR,
    )


# ── Load ───────────────────────────────────────────────────────────────────────

def load_index() -> Tuple[faiss.Index, List[dict]]:
    """Load persisted FAISS index and metadata from disk."""
    if not _INDEX_PATH.exists() or not _META_PATH.exists():
        raise FileNotFoundError(
            "FAISS index not found. Run the initialisation step first "
            "(click 'Initialize System' in the Streamlit sidebar, or run "
            "`python -c \"from rag.vector_store import *; from rag.document_loader import *; "
            "from rag.embeddings import *; build_index(load_all_chunks(), embed_texts([c['text'] for c in load_all_chunks()]))\"`)."
        )

    index = faiss.read_index(str(_INDEX_PATH))
    with open(_META_PATH, "r", encoding="utf-8") as f:
        metadata = json.load(f)

    log.info("FAISS index loaded: %d vectors", index.ntotal)
    return index, metadata


def index_exists() -> bool:
    return _INDEX_PATH.exists() and _META_PATH.exists()
