"""Pydantic v2 models for all inputs, intermediate structures, and outputs."""

from __future__ import annotations

from enum import Enum
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


# ── Enumerations ──────────────────────────────────────────────────────────────

class IssueType(str, Enum):
    REFUND = "refund"
    RETURN = "return"
    SHIPPING = "shipping"
    DAMAGED = "damaged"
    CANCELLATION = "cancellation"
    PAYMENT = "payment"
    PROMOTION = "promotion"
    LOST_PACKAGE = "lost_package"
    SUBSCRIPTION = "subscription"
    OTHER = "other"


class Decision(str, Enum):
    APPROVE = "approve"
    DENY = "deny"
    PARTIAL = "partial"
    ESCALATE = "escalate"


class Priority(str, Enum):
    LOW = "low"
    NORMAL = "normal"
    HIGH = "high"
    URGENT = "urgent"


# ── Input ─────────────────────────────────────────────────────────────────────

class OrderContext(BaseModel):
    order_id: str = ""
    customer_id: str = ""
    order_date: str = ""
    delivery_date: str = ""
    product_category: str = ""
    product_name: str = ""
    order_total: float = 0.0
    payment_method: str = ""
    shipping_method: str = ""
    region: str = "US"
    is_marketplace: bool = False
    seller_id: str = ""
    days_since_delivery: Optional[int] = None
    previous_returns: int = 0
    loyalty_tier: str = "standard"
    additional_context: Dict[str, Any] = Field(default_factory=dict)


class TicketInput(BaseModel):
    ticket_id: str
    ticket_text: str
    order_context: OrderContext = Field(default_factory=OrderContext)


# ── Intermediate ──────────────────────────────────────────────────────────────

class Citation(BaseModel):
    doc_id: str
    doc_title: str
    section_id: str
    section_header: str
    chunk_text: str
    relevance_score: float = Field(ge=0.0, le=1.0)


class RetrievedChunk(BaseModel):
    chunk_id: str
    doc_id: str
    doc_title: str
    section_id: str
    section_header: str
    text: str
    score: float


class TriageResult(BaseModel):
    issue_type: IssueType
    confidence: float = Field(ge=0.0, le=1.0)
    clarifying_questions: List[str] = Field(default_factory=list)
    needs_clarification: bool = False
    missing_fields: List[str] = Field(default_factory=list)
    key_entities: List[str] = Field(default_factory=list)
    priority: Priority = Priority.NORMAL
    search_query: str = ""


class ResolutionResult(BaseModel):
    decision: Decision
    rationale: str
    customer_response: str
    citations: List[Citation]
    internal_notes: str
    confidence: float = Field(ge=0.0, le=1.0)


class ComplianceResult(BaseModel):
    passed: bool
    unsupported_claims: List[str] = Field(default_factory=list)
    feedback: str = ""
    recommendation: str = ""


# ── Final Output ──────────────────────────────────────────────────────────────

class FinalOutput(BaseModel):
    ticket_id: str
    issue_classification: str
    confidence: float
    priority: str
    clarifying_questions: List[str]
    decision: str
    rationale: str
    customer_response: str
    citations: List[Citation]
    internal_notes: str
    compliance_passed: bool
    compliance_feedback: str
    escalated: bool
    retrieved_docs_count: int
    regeneration_count: int
    agent_trace: List[Dict[str, Any]]
    error: Optional[str] = None
