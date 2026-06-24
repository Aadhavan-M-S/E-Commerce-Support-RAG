"""
Triage Agent
------------
Classifies the customer support ticket, detects missing information, and
generates clarifying questions when needed.

LLM backend: Ollama (llama3.2:latest by default, fully local).
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path
from typing import Any, Dict

sys.path.insert(0, str(Path(__file__).parent.parent))

from utils.llm import chat
from utils.logger import get_logger
from utils.models import IssueType, Priority, TriageResult

log = get_logger("agent.triage")

# ── Prompt ────────────────────────────────────────────────────────────────────

_SYSTEM_PROMPT = """You are a triage specialist for an e-commerce customer support platform.
Classify the customer support ticket and identify what information is needed.

You MUST respond with valid JSON only. No prose, no markdown fences, no explanation.

JSON schema:
{
  "issue_type": one of ["refund","return","shipping","damaged","cancellation",
                        "payment","promotion","lost_package","subscription","other"],
  "confidence": float 0.0-1.0,
  "clarifying_questions": [],
  "needs_clarification": bool,
  "missing_fields": [],
  "key_entities": [],
  "priority": one of ["low","normal","high","urgent"],
  "search_query": "1-2 sentence query to retrieve relevant policy documents"
}

Rules:
- clarifying_questions: up to 3 strings; empty list if ticket has enough info
- needs_clarification: true only when clarifying_questions is non-empty
- missing_fields: names of order data fields that would help resolve the ticket
- key_entities: product names, order IDs, dates, dollar amounts mentioned
- search_query: written to retrieve the right policy docs from a vector store"""


def _build_prompt(ticket_text: str, order_context: dict) -> str:
    ctx_lines = [
        f"  {k}: {v}"
        for k, v in order_context.items()
        if v not in (None, "", 0, 0.0, False, {})
    ]
    ctx_str = "\n".join(ctx_lines) if ctx_lines else "  (no order context provided)"
    return (
        f"Customer ticket:\n\"\"\"\n{ticket_text}\n\"\"\"\n\n"
        f"Order context:\n{ctx_str}\n\n"
        "Classify this ticket and produce the JSON response."
    )


# ── Node function ──────────────────────────────────────────────────────────────

def run_triage(state: Dict[str, Any]) -> Dict[str, Any]:
    """LangGraph node: Triage Agent."""
    t0 = time.time()
    log.info("[Triage] Processing ticket: %s", state.get("ticket_id", "?"))

    ticket_text: str = state.get("ticket_text", "")
    order_context: dict = state.get("order_context", {})

    raw = ""
    try:
        raw = chat(_SYSTEM_PROMPT, _build_prompt(ticket_text, order_context))

        # Strip accidental markdown fences that some models add
        if "```" in raw:
            parts = raw.split("```")
            for part in parts:
                stripped = part.lstrip("json").strip()
                if stripped.startswith("{"):
                    raw = stripped
                    break

        data = json.loads(raw)

    except json.JSONDecodeError as exc:
        log.error("[Triage] JSON parse error: %s | raw=%r", exc, raw[:300])
        data = _fallback_triage(ticket_text)
    except Exception as exc:
        log.error("[Triage] LLM call failed: %s", exc)
        data = _fallback_triage(ticket_text)

    elapsed = time.time() - t0

    result = TriageResult(
        issue_type=_coerce_issue_type(data.get("issue_type", "other")),
        confidence=float(data.get("confidence", 0.5)),
        clarifying_questions=data.get("clarifying_questions", [])[:3],
        needs_clarification=bool(data.get("needs_clarification", False)),
        missing_fields=data.get("missing_fields", []),
        key_entities=data.get("key_entities", []),
        priority=_coerce_priority(data.get("priority", "normal")),
        search_query=data.get("search_query", ticket_text[:200]),
    )

    log.info(
        "[Triage] Done in %.2fs | type=%s conf=%.2f clarify=%s",
        elapsed, result.issue_type, result.confidence, result.needs_clarification,
    )

    trace_entry = {
        "agent": "triage",
        "elapsed_s": round(elapsed, 2),
        "issue_type": result.issue_type,
        "confidence": result.confidence,
        "needs_clarification": result.needs_clarification,
        "search_query": result.search_query,
    }

    return {
        "issue_type": result.issue_type.value,
        "confidence": result.confidence,
        "clarifying_questions": result.clarifying_questions,
        "needs_clarification": result.needs_clarification,
        "missing_fields": result.missing_fields,
        "key_entities": result.key_entities,
        "priority": result.priority.value,
        "search_query": result.search_query,
        "agent_trace": state.get("agent_trace", []) + [trace_entry],
    }


# ── Helpers ───────────────────────────────────────────────────────────────────

def _coerce_issue_type(value: str) -> IssueType:
    try:
        return IssueType(value.lower())
    except ValueError:
        return IssueType.OTHER


def _coerce_priority(value: str) -> Priority:
    try:
        return Priority(value.lower())
    except ValueError:
        return Priority.NORMAL


def _fallback_triage(ticket_text: str) -> dict:
    text_lower = ticket_text.lower()
    issue = "other"
    for keyword, itype in [
        ("refund", "refund"), ("return", "return"), ("cancel", "cancellation"),
        ("ship", "shipping"), ("damage", "damaged"), ("lost", "lost_package"),
        ("missing", "lost_package"), ("payment", "payment"),
        ("coupon", "promotion"), ("promo", "promotion"),
        ("subscri", "subscription"),
    ]:
        if keyword in text_lower:
            issue = itype
            break
    return {
        "issue_type": issue,
        "confidence": 0.4,
        "clarifying_questions": [],
        "needs_clarification": False,
        "missing_fields": [],
        "key_entities": [],
        "priority": "normal",
        "search_query": ticket_text[:200],
    }
