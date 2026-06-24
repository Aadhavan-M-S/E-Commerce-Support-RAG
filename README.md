# Agentic RAG System — E-Commerce Customer Support Resolution

A production-quality, multi-agent retrieval-augmented generation system that takes a customer support ticket, retrieves grounding policy documents, and produces a fully cited, compliance-verified resolution.

---

## Architecture

```
Customer Ticket + Order Context
        │
        ▼
┌───────────────┐
│  Triage Agent │  Classifies issue, detects missing info,
│               │  generates up to 3 clarifying questions
└───────┬───────┘
        │
   ┌────┴────────────────┐
   │ needs clarification? │
   └────┬────────────────┘
        │ No              │ Yes → send questions → END
        ▼
┌──────────────────────┐
│ Policy Retriever     │  Queries FAISS (no LLM), returns
│ Agent                │  top-5 chunks with citations
└──────────┬───────────┘
           ▼
┌──────────────────────┐
│ Resolution Agent     │  Uses ONLY retrieved chunks.
│                      │  Outputs: decision, rationale,
│                      │  customer response, citations
└──────────┬───────────┘
           ▼
┌──────────────────────┐
│ Compliance Agent     │  Audits every claim against
│                      │  retrieved policy excerpts
└──────────┬───────────┘
           │
   ┌───────┴──────────────────┐
   │  passed?                  │
   └───┬──────────────────┬───┘
       │ Yes              │ No (retry < 2)
       ▼                  └──────► Resolution Agent (regen)
      END                        │
                         (retry ≥ 2)
                                 └──────► Escalate → END
```

**Tech stack:**

| Layer | Choice | Reason |
|---|---|---|
| Orchestration | LangGraph 0.2.x | Stateful graph with conditional routing and retry loops |
| Embeddings | sentence-transformers `all-MiniLM-L6-v2` | 80 MB, 384-dim, offline, no API key |
| Vector Store | FAISS `IndexFlatIP` | Exact cosine search, zero external service |
| LLM | Ollama llama3.2:latest (local) | Fully offline, no API key, structured JSON outputs |
| Structured data | Pydantic v2 | Type-safe state and output models |
| UI | Streamlit | Rapid professional dashboard |

---

## Project Structure

```
E-Commerce-Support/
├── app.py                    # Streamlit dashboard (entry point)
├── requirements.txt
├── README.md
│
├── data/
│   ├── generate_policies.py  # Creates 30 synthetic policy JSON files
│   └── policies/             # Auto-generated JSON policy documents
│       └── faiss_index/      # Auto-generated FAISS artefacts
│
├── rag/
│   ├── document_loader.py    # Load + chunk policy JSON files
│   ├── embeddings.py         # sentence-transformers wrapper
│   ├── vector_store.py       # FAISS build / load / persist
│   └── retriever.py          # PolicyRetriever (multi-query, dedup)
│
├── agents/
│   ├── triage.py             # Triage Agent
│   ├── retriever_agent.py    # Policy Retriever Agent (no LLM)
│   ├── resolution.py         # Resolution Agent
│   └── compliance.py         # Compliance Agent
│
├── graph/
│   ├── state.py              # SupportState TypedDict
│   └── workflow.py           # LangGraph graph + initialise_system()
│
├── utils/
│   ├── config.py             # All tuneable settings
│   ├── logger.py             # Shared logger factory
│   └── models.py             # Pydantic models
│
└── eval/
    ├── test_cases.py         # 20 synthetic test cases
    └── evaluate.py           # Evaluation harness + metrics
```

---

## Setup Instructions

### 1. Prerequisites

- Python 3.10 or higher
- [Ollama](https://ollama.com) installed and running locally — **no API key required**

### 2. Pull the model

```bash
ollama pull llama3.2:latest
ollama serve          # keep this running in a terminal
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```
```bash
pip install --upgrade torch torchvision transformers
```
On first run, sentence-transformers will download the `all-MiniLM-L6-v2` embedding model (~80 MB).

### 4. (Optional) Override defaults via .env

```
OLLAMA_BASE_URL=http://localhost:11434   # default
OLLAMA_MODEL=llama3.2:latest            # default
```

No `.env` file is required for the standard setup.

### 5. Run the Streamlit dashboard

```bash
streamlit run app.py
```

On first launch, click **Initialize System** in the sidebar. This will:
1. Generate 30 synthetic policy documents into `data/policies/`
2. Chunk and embed all documents
3. Build and persist the FAISS index to `data/faiss_index/`

This takes approximately **60–120 seconds** on first run. Subsequent launches load the cached index instantly.

### 6. (Optional) Pre-build the index from the command line

```bash
python data/generate_policies.py
python -c "
from rag.document_loader import load_all_chunks
from rag.embeddings import embed_texts
from rag.vector_store import build_index
chunks = load_all_chunks()
vectors = embed_texts([c['text'] for c in chunks])
build_index(chunks, vectors)
print('Index built.')
"
```

---

## Running Evaluations

Make sure `ollama serve` is running, then:

```bash
python eval/evaluate.py
# Run only first 5 cases
python eval/evaluate.py --limit 5
# Save detailed JSON results
python eval/evaluate.py --output results.json
```

Metrics computed:

| Metric | Description |
|---|---|
| `citation_coverage` | % of responses that include at least one policy citation |
| `unsupported_claim_rate` | % of responses that failed compliance audit |
| `escalation_accuracy` | % of escalate-expected cases correctly escalated |
| `decision_accuracy` | % of decisions matching expected label |
| `avg_chunks_retrieved` | Average FAISS chunks per ticket |
| `avg_latency_s` | Average end-to-end pipeline latency |

---

## Configuration

All tuneable settings live in `utils/config.py`:

| Setting | Default | Description |
|---|---|---|
| `EMBEDDING_MODEL` | `all-MiniLM-L6-v2` | sentence-transformers model name |
| `CHUNK_SIZE` | `1000` | Characters per chunk |
| `CHUNK_OVERLAP` | `150` | Overlap between consecutive chunks |
| `TOP_K` | `5` | Retrieved chunks per query |
| `SIMILARITY_THRESHOLD` | `0.25` | Minimum cosine score to include a chunk |
| `OLLAMA_MODEL` | `llama3.2:latest` | Ollama model tag (must be pulled first) |
| `MAX_COMPLIANCE_RETRIES` | `2` | Re-generation attempts before escalation |

---

## Example Inputs and Outputs

### Input

**Ticket:**
```
I received my wireless headphones three days ago and they stopped working
after the first use. The right earcup produces no sound. I'd like to return
them for a full refund please. Order #ORD-88421.
```

**Order Context:**
```json
{
  "order_id": "ORD-88421",
  "product_category": "Electronics",
  "order_total": 149.99,
  "days_since_delivery": 3,
  "region": "US"
}
```

### Output

```
Classification : return (confidence: 0.97)
Priority       : high

Decision       : APPROVE

Rationale      : The item is defective on arrival within the 15-day electronics
                 return window (POL-003-S1). Prepaid return label is required for
                 defective electronics returns. Full refund applies per POL-001-S4.

Customer Response:
  We are sorry to hear your headphones are not functioning as expected. Because
  this is a defect that appeared within our return window, we are happy to approve
  a full refund. Please check your email for a prepaid return shipping label.
  Your refund will be processed within 3–5 business days of us receiving the item.

Citations:
  [POL-003 / POL-003-S1] Electronics Returns — Electronics Return Window and Eligibility
  [POL-001 / POL-001-S4] Standard Return Policy — Refund Processing Timelines
  [POL-014 / POL-014-S1] Damaged and Defective Items — Reporting Damaged Items

Compliance     : PASSED
Internal Notes : Dispatch prepaid return label. Flag as DOA for product quality tracking.
```

---

## Design Decisions

**Why `all-MiniLM-L6-v2`?**
Runs entirely offline with no API costs for embeddings. Produces 384-dimensional embeddings with strong semantic similarity quality for policy text retrieval. Downloaded once and cached by sentence-transformers.

**Why FAISS `IndexFlatIP`?**
At 30 documents / ~800 chunks, exact nearest-neighbour search is fast (sub-millisecond). No approximation trade-offs needed. Persisted to disk so the index survives process restarts.

**Chunk size 1000 chars / overlap 150 chars:**
Policy paragraphs run 150–250 words (~800–1200 chars). A 1000-char chunk captures one complete policy statement. 150-char overlap ensures sentences that span chunk boundaries are still retrievable.

**Why no LangChain chains or agents?**
The Ollama SDK is called directly in each agent via `utils/llm.py`. LangGraph is used solely for graph orchestration (state machine, conditional routing, retry loops). This keeps dependencies minimal and the code transparent.

**Compliance loop:**
The compliance agent re-reads both the retrieved policy chunks and the resolution output, then audits each factual claim. Failed audits return specific, actionable feedback so the resolution agent can correct the precise offending claims rather than regenerating blindly.
