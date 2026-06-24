"""
LangGraph shared state definition.

TypedDict with total=False so nodes can return partial updates –
LangGraph merges returned dicts into the state automatically.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional, TypedDict


class SupportState(TypedDict, total=False):
    # ── Input ─────────────────────────────────────────────────────────────────
    ticket_id: str
    ticket_text: str
    order_context: Dict[str, Any]

    # ── Triage ────────────────────────────────────────────────────────────────
    issue_type: str
    confidence: float
    clarifying_questions: List[str]
    needs_clarification: bool
    missing_fields: List[str]
    key_entities: List[str]
    priority: str
    search_query: str

    # ── Retrieval ─────────────────────────────────────────────────────────────
    retrieved_chunks: List[Dict[str, Any]]
    query_used: str

    # ── Resolution ────────────────────────────────────────────────────────────
    decision: str                        # approve | deny | partial | escalate
    rationale: str
    customer_response: str
    citations: List[Dict[str, Any]]
    internal_notes: str
    resolution_confidence: float

    # ── Compliance ────────────────────────────────────────────────────────────
    compliance_passed: bool
    compliance_feedback: str
    unsupported_claims: List[str]
    regeneration_count: int

    # ── Terminal ──────────────────────────────────────────────────────────────
    escalated: bool
    error: Optional[str]
    agent_trace: List[Dict[str, Any]]
