"""
LangGraph workflow definition.

Graph topology
──────────────
START
  └─► triage
        ├─► [needs_clarification=True]  ──► clarify  ──► END
        └─► [else]  ──────────────────► retriever
                                             └─► resolution
                                                   └─► compliance
                                                         ├─► [passed]  ──────────────────► END
                                                         ├─► [failed, retries < max] ──► resolution (loop)
                                                         └─► [failed, retries ≥ max] ──► escalate ──► END

Nodes are plain Python functions; the retriever node has the PolicyRetriever
injected via a closure so the compiled graph is self-contained.
"""

from __future__ import annotations

import sys
from functools import partial
from pathlib import Path
from typing import Any, Dict

sys.path.insert(0, str(Path(__file__).parent.parent))

from langgraph.graph import END, START, StateGraph

from agents.compliance import run_compliance
from agents.resolution import run_resolution
from agents.retriever_agent import run_retriever
from agents.triage import run_triage
from graph.state import SupportState
from rag.retriever import PolicyRetriever
from utils.config import MAX_COMPLIANCE_RETRIES
from utils.logger import get_logger

log = get_logger("graph.workflow")


# ── Terminal node helpers ──────────────────────────────────────────────────────

def _clarify_node(state: SupportState) -> Dict[str, Any]:
    """Marks the ticket as needing clarification (terminal path)."""
    log.info("[Workflow] Ticket %s needs clarification", state.get("ticket_id"))
    return {
        "decision": "escalate",
        "escalated": False,
        "customer_response": _format_clarification(state),
        "rationale": "Insufficient information to make a policy-grounded decision.",
        "internal_notes": "Awaiting customer clarification.",
        "compliance_passed": True,
        "agent_trace": state.get("agent_trace", []) + [{"agent": "clarify", "action": "sent_questions"}],
    }


def _escalate_node(state: SupportState) -> Dict[str, Any]:
    """Marks the ticket as escalated after compliance exhaustion."""
    log.info("[Workflow] Ticket %s escalated after max retries", state.get("ticket_id"))
    return {
        "escalated": True,
        "decision": "escalate",
        "internal_notes": (
            state.get("internal_notes", "")
            + f"\n[ESCALATED] Compliance failed after {MAX_COMPLIANCE_RETRIES} attempts. "
            f"Unsupported claims: {state.get('unsupported_claims', [])}"
        ),
        "customer_response": (
            "Thank you for your patience. Your request requires specialised review "
            "and has been escalated to our senior support team. A representative will "
            "contact you within one business day."
        ),
        "agent_trace": state.get("agent_trace", []) + [
            {"agent": "escalate", "reason": "compliance_exhausted",
             "regeneration_count": state.get("regeneration_count", 0)}
        ],
    }


def _increment_regen(state: SupportState) -> Dict[str, Any]:
    """Bumps regeneration_count before re-running resolution."""
    count = state.get("regeneration_count", 0) + 1
    log.info("[Workflow] Triggering resolution regen #%d", count)
    return {"regeneration_count": count}


# ── Routing functions ──────────────────────────────────────────────────────────

def _route_after_triage(state: SupportState) -> str:
    if state.get("needs_clarification"):
        return "clarify"
    return "retriever"


def _route_after_compliance(state: SupportState) -> str:
    if state.get("compliance_passed"):
        return END

    regen = state.get("regeneration_count", 0)
    if regen < MAX_COMPLIANCE_RETRIES:
        return "increment_regen"
    return "escalate"


def _format_clarification(state: SupportState) -> str:
    questions = state.get("clarifying_questions", [])
    if not questions:
        return (
            "Thank you for contacting us. Could you please provide more details "
            "about your order so we can assist you better?"
        )
    q_list = "\n".join(f"  {i+1}. {q}" for i, q in enumerate(questions))
    return (
        "Thank you for contacting us. To resolve your request as quickly as possible, "
        "could you please provide answers to the following:\n\n"
        f"{q_list}\n\n"
        "Once we have this information, we will process your request promptly."
    )


# ── Graph builder ──────────────────────────────────────────────────────────────

def build_graph(retriever: PolicyRetriever) -> Any:
    """
    Compile and return the LangGraph CompiledGraph.

    Parameters
    ----------
    retriever : pre-initialised PolicyRetriever (FAISS index already loaded)
    """
    # Bind the retriever into the retriever node via partial
    retriever_node = partial(run_retriever, retriever=retriever)

    builder = StateGraph(SupportState)

    # Register nodes
    builder.add_node("triage",          run_triage)
    builder.add_node("retriever",       retriever_node)
    builder.add_node("resolution",      run_resolution)
    builder.add_node("compliance",      run_compliance)
    builder.add_node("clarify",         _clarify_node)
    builder.add_node("increment_regen", _increment_regen)
    builder.add_node("escalate",        _escalate_node)

    # Edges
    builder.add_edge(START,             "triage")
    builder.add_edge("retriever",       "resolution")
    builder.add_edge("resolution",      "compliance")
    builder.add_edge("increment_regen", "resolution")
    builder.add_edge("clarify",         END)
    builder.add_edge("escalate",        END)

    # Conditional routing
    builder.add_conditional_edges(
        "triage",
        _route_after_triage,
        {"clarify": "clarify", "retriever": "retriever"},
    )
    builder.add_conditional_edges(
        "compliance",
        _route_after_compliance,
        {"increment_regen": "increment_regen", "escalate": "escalate", END: END},
    )

    graph = builder.compile()
    log.info("LangGraph workflow compiled successfully")
    return graph


# ── Initialisation helper ──────────────────────────────────────────────────────

def initialise_system() -> Any:
    """
    Build FAISS index from policy documents (if not already built) and
    return the compiled LangGraph.

    Safe to call multiple times – idempotent.
    """
    from rag.document_loader import load_all_chunks
    from rag.embeddings import embed_texts
    from rag.vector_store import build_index, index_exists, load_index

    if not index_exists():
        log.info("Building FAISS index from scratch...")
        chunks = load_all_chunks()
        texts = [c["text"] for c in chunks]
        vectors = embed_texts(texts)
        build_index(chunks, vectors)
    else:
        log.info("FAISS index already exists – skipping rebuild")

    faiss_index, metadata = load_index()
    retriever = PolicyRetriever(faiss_index, metadata)
    return build_graph(retriever)


def run_ticket(graph: Any, ticket_id: str, ticket_text: str, order_context: dict) -> SupportState:
    """
    Convenience wrapper to invoke the graph on a single ticket.

    Returns the final SupportState dict.
    """
    initial_state: SupportState = {
        "ticket_id": ticket_id,
        "ticket_text": ticket_text,
        "order_context": order_context,
        "regeneration_count": 0,
        "agent_trace": [],
        "escalated": False,
        "compliance_passed": False,
    }

    log.info("Invoking graph for ticket %s", ticket_id)
    final_state = graph.invoke(initial_state)
    log.info(
        "Ticket %s resolved: decision=%s  escalated=%s",
        ticket_id,
        final_state.get("decision", "?"),
        final_state.get("escalated", False),
    )
    return final_state
