"""
Policy Retriever Agent
----------------------
Uses the FAISS-backed PolicyRetriever to fetch the most relevant policy chunks
for the triaged issue type and ticket text.

No LLM is called here – this is pure vector search.
Outputs: retrieved_chunks, query_used
"""

from __future__ import annotations

import sys
import time
from pathlib import Path
from typing import Any, Dict

sys.path.insert(0, str(Path(__file__).parent.parent))

from utils.config import TOP_K
from utils.logger import get_logger
from rag.retriever import PolicyRetriever

log = get_logger("agent.retriever")


# ── Composite query builder ────────────────────────────────────────────────────

_ISSUE_TYPE_KEYWORDS: Dict[str, str] = {
    "refund":       "refund policy eligibility timelines processing",
    "return":       "return policy window conditions process",
    "shipping":     "shipping delivery timeframe tracking",
    "damaged":      "damaged defective item reporting replacement",
    "cancellation": "cancellation policy cancel order",
    "payment":      "payment refund billing charge dispute",
    "promotion":    "promotion coupon discount code policy",
    "lost_package": "lost missing stolen package investigation claim",
    "subscription": "subscription cancel pause refund recurring",
    "other":        "customer support resolution policy",
}


def _build_queries(state: Dict[str, Any]) -> list[str]:
    """Build 1-3 targeted search queries from triage output."""
    ticket_text: str = state.get("ticket_text", "")
    issue_type: str = state.get("issue_type", "other")
    search_query: str = state.get("search_query", "")
    order_ctx: dict = state.get("order_context", {})

    queries = []

    # Primary: triage-generated search query
    if search_query:
        queries.append(search_query)

    # Secondary: issue-type keyword booster
    kw = _ISSUE_TYPE_KEYWORDS.get(issue_type, "")
    if kw:
        queries.append(kw)

    # Tertiary: region / marketplace specialisation
    region = order_ctx.get("region", "")
    is_marketplace = order_ctx.get("is_marketplace", False)
    if region and region not in ("US", ""):
        queries.append(f"regional policy {region} {issue_type}")
    if is_marketplace:
        queries.append(f"marketplace seller {issue_type} policy")

    return queries[:3]  # cap at 3


# ── Node function ──────────────────────────────────────────────────────────────

def run_retriever(state: Dict[str, Any], retriever: PolicyRetriever) -> Dict[str, Any]:
    """
    LangGraph node: Policy Retriever Agent.

    Parameters
    ----------
    state     : current graph state
    retriever : pre-initialised PolicyRetriever (injected at graph build time)
    """
    t0 = time.time()
    log.info("[Retriever] Starting for ticket %s", state.get("ticket_id", "?"))

    queries = _build_queries(state)
    log.info("[Retriever] Queries: %s", queries)

    chunks = retriever.retrieve_multi(queries, top_k=TOP_K)

    # Serialise to plain dicts for JSON-safe state storage
    chunk_dicts = [c.model_dump() for c in chunks]

    elapsed = time.time() - t0
    log.info(
        "[Retriever] Done in %.2fs  |  %d chunks returned", elapsed, len(chunks)
    )

    trace_entry = {
        "agent": "retriever",
        "elapsed_s": round(elapsed, 2),
        "queries": queries,
        "chunks_returned": len(chunks),
        "top_scores": [round(c.score, 3) for c in chunks],
    }

    return {
        "retrieved_chunks": chunk_dicts,
        "query_used": " | ".join(queries),
        "agent_trace": state.get("agent_trace", []) + [trace_entry],
    }
