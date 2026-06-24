"""
High-level retriever used by the Policy Retriever Agent.

Accepts a natural-language query, embeds it, searches the FAISS index,
and returns the top-k most relevant chunks with de-duplication so the same
policy section is not returned twice.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import List, Optional, Tuple

import faiss
import numpy as np

sys.path.insert(0, str(Path(__file__).parent.parent))

from utils.config import SIMILARITY_THRESHOLD, TOP_K
from utils.logger import get_logger
from utils.models import RetrievedChunk

log = get_logger("rag.retriever")


class PolicyRetriever:
    """Stateless retriever that wraps a pre-loaded FAISS index."""

    def __init__(self, index: faiss.Index, metadata: List[dict]) -> None:
        self._index = index
        self._meta = metadata
        log.info("PolicyRetriever ready (%d chunks indexed)", len(metadata))

    def retrieve(
        self,
        query: str,
        top_k: int = TOP_K,
        threshold: float = SIMILARITY_THRESHOLD,
    ) -> List[RetrievedChunk]:
        """
        Search for the top-k most relevant policy chunks for a query.

        Returns
        -------
        List[RetrievedChunk] sorted by descending similarity score,
        de-duplicated at the (doc_id, section_id) level so the caller
        gets breadth across different policy sections.
        """
        from rag.embeddings import embed_query  # deferred to avoid circular

        query_vec = embed_query(query)  # shape (1, dim)

        k_search = min(top_k * 4, len(self._meta))  # over-fetch for dedup
        scores, indices = self._index.search(query_vec, k_search)

        scores = scores[0]   # flatten batch dim
        indices = indices[0]

        seen_sections: set = set()
        results: List[RetrievedChunk] = []

        for score, idx in zip(scores, indices):
            if idx < 0:           # FAISS sentinel for "not enough results"
                continue
            if float(score) < threshold:
                continue

            chunk = self._meta[idx]
            dedup_key = (chunk["doc_id"], chunk["section_id"])
            if dedup_key in seen_sections:
                continue
            seen_sections.add(dedup_key)

            results.append(
                RetrievedChunk(
                    chunk_id=chunk["chunk_id"],
                    doc_id=chunk["doc_id"],
                    doc_title=chunk["doc_title"],
                    section_id=chunk["section_id"],
                    section_header=chunk["section_header"],
                    text=chunk["text"],
                    score=float(score),
                )
            )

            if len(results) >= top_k:
                break

        log.info(
            "Query '%s...' -> %d chunks (threshold=%.2f)",
            query[:60], len(results), threshold,
        )
        return results

    def retrieve_multi(
        self,
        queries: List[str],
        top_k: int = TOP_K,
        threshold: float = SIMILARITY_THRESHOLD,
    ) -> List[RetrievedChunk]:
        """
        Retrieve for multiple queries and merge results, re-ranking by max score.
        Useful when the triage agent produces several search facets.
        """
        combined: dict[str, RetrievedChunk] = {}

        for q in queries:
            for chunk in self.retrieve(q, top_k=top_k, threshold=threshold):
                key = chunk.chunk_id
                if key not in combined or chunk.score > combined[key].score:
                    combined[key] = chunk

        # Sort by score descending, cap at top_k
        merged = sorted(combined.values(), key=lambda c: c.score, reverse=True)
        return merged[:top_k]
