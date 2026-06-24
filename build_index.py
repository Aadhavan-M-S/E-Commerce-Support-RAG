"""One-shot script: generate policies (if needed) + build FAISS index.
No API key required - uses local Ollama for LLM and sentence-transformers for embeddings."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from utils.config import POLICIES_DIR
from utils.logger import get_logger

log = get_logger("build_index")


def main():
    # 1. Generate policy JSON files if missing
    if not list(POLICIES_DIR.glob("*.json")):
        log.info("No policy files found — generating...")
        from data.generate_policies import generate_policies
        generate_policies()
    else:
        log.info("Policy files present (%d files)", len(list(POLICIES_DIR.glob("*.json"))))

    # 2. Load + chunk
    from rag.document_loader import load_all_chunks
    log.info("Loading and chunking documents...")
    chunks = load_all_chunks()
    log.info("  %d chunks loaded", len(chunks))

    # 3. Embed
    from rag.embeddings import embed_texts
    log.info("Embedding chunks (downloading model on first run ~80 MB)...")
    texts = [c["text"] for c in chunks]
    vectors = embed_texts(texts)
    log.info("  Embeddings shape: %s", vectors.shape)

    # 4. Build + persist FAISS index
    from rag.vector_store import build_index
    log.info("Building FAISS index...")
    build_index(chunks, vectors)
    log.info("Index ready. Run:  streamlit run app.py")


if __name__ == "__main__":
    main()
