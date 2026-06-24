"""
Singleton wrapper around sentence-transformers.

Why all-MiniLM-L6-v2?
  • 80 MB on disk – ships without API keys or internet at inference time
  • 384-dimensional output – small enough for fast FAISS search
  • Strong performance on semantic similarity benchmarks (MTEB)
  • Actively maintained by the sentence-transformers project
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import List

import numpy as np

sys.path.insert(0, str(Path(__file__).parent.parent))

from utils.config import EMBEDDING_MODEL
from utils.logger import get_logger

log = get_logger("rag.embeddings")

_model = None  # lazy singleton


def _get_model():
    global _model
    if _model is None:
        from sentence_transformers import SentenceTransformer  # deferred import
        log.info("Loading embedding model: %s", EMBEDDING_MODEL)
        _model = SentenceTransformer(EMBEDDING_MODEL)
        log.info("Embedding model loaded (dim=%d)", _model.get_sentence_embedding_dimension())
    return _model


def embed_texts(texts: List[str]) -> np.ndarray:
    """
    Return L2-normalised embeddings as float32 ndarray of shape (N, dim).
    Normalisation enables cosine similarity via inner-product FAISS index.
    """
    model = _get_model()
    vectors = model.encode(
        texts,
        batch_size=64,
        show_progress_bar=False,
        convert_to_numpy=True,
        normalize_embeddings=True,   # cosine via dot-product
    )
    return vectors.astype(np.float32)


def embed_query(query: str) -> np.ndarray:
    """Single-query convenience wrapper – returns shape (1, dim)."""
    return embed_texts([query])
