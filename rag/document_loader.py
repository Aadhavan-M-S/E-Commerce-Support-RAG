"""
Load policy JSON files, split them into overlapping text chunks, and attach
metadata so every chunk can be traced back to its source document and section.

Chunk strategy
--------------
chunk_size    = 1000 chars  ≈ 200-250 words  (one complete policy paragraph)
chunk_overlap = 150  chars  ≈ 30 words       (preserves cross-boundary context)

Why character-based rather than token-based?  Policy text is dense prose; the
character count is stable across different tokenisers, making the pipeline
portable without a heavy tokeniser dependency.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import List

sys.path.insert(0, str(Path(__file__).parent.parent))

from utils.config import CHUNK_OVERLAP, CHUNK_SIZE, POLICIES_DIR
from utils.logger import get_logger
from utils.models import RetrievedChunk

log = get_logger("rag.document_loader")


# ──────────────────────────────────────────────────────────────────────────────

def _clean(text: str) -> str:
    """Normalise whitespace while preserving paragraph breaks."""
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def _chunk_text(text: str, chunk_size: int, overlap: int) -> List[str]:
    """Sliding-window character-level chunker that respects sentence endings."""
    chunks: List[str] = []
    start = 0
    length = len(text)

    while start < length:
        end = min(start + chunk_size, length)

        # Try to end the chunk at a sentence boundary (. ! ?)
        if end < length:
            boundary = max(
                text.rfind(". ", start, end),
                text.rfind("! ", start, end),
                text.rfind("? ", start, end),
                text.rfind("\n", start, end),
            )
            if boundary > start + chunk_size // 2:
                end = boundary + 1  # include the punctuation

        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)

        # If we've consumed to the end of the text, stop.
        if end >= length:
            break

        # Always advance by at least 1 char to guarantee termination.
        start = max(start + 1, end - overlap)

    return chunks


def load_all_chunks() -> List[dict]:
    """
    Read every JSON policy file, chunk each section, and return a flat list
    of chunk dicts ready for embedding.

    Each dict has the keys:
        chunk_id, doc_id, doc_title, section_id, section_header, text, score
    (score is 0.0 as a placeholder – filled in at retrieval time)
    """
    if not POLICIES_DIR.exists():
        raise FileNotFoundError(
            f"Policies directory not found: {POLICIES_DIR}\n"
            "Run:  python data/generate_policies.py"
        )

    policy_files = sorted(POLICIES_DIR.glob("*.json"))
    if not policy_files:
        raise FileNotFoundError(
            f"No policy JSON files found in {POLICIES_DIR}.\n"
            "Run:  python data/generate_policies.py"
        )

    all_chunks: List[dict] = []
    chunk_counter = 0

    for path in policy_files:
        try:
            doc = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            log.warning("Skipping malformed JSON %s: %s", path.name, exc)
            continue

        doc_id = doc.get("id", path.stem)
        doc_title = doc.get("title", path.stem)

        for section in doc.get("sections", []):
            section_id = section.get("id", f"{doc_id}-S?")
            section_header = section.get("header", "")
            raw_content = _clean(section.get("content", ""))

            if not raw_content:
                continue

            # Prepend a short header so each chunk carries its own context
            header_prefix = f"[{doc_title} | {section_header}]\n"
            full_text = header_prefix + raw_content

            for chunk_text in _chunk_text(full_text, CHUNK_SIZE, CHUNK_OVERLAP):
                all_chunks.append(
                    {
                        "chunk_id": f"C{chunk_counter:05d}",
                        "doc_id": doc_id,
                        "doc_title": doc_title,
                        "section_id": section_id,
                        "section_header": section_header,
                        "text": chunk_text,
                        "score": 0.0,
                    }
                )
                chunk_counter += 1

    log.info(
        "Loaded %d chunks from %d policy files", len(all_chunks), len(policy_files)
    )
    return all_chunks
