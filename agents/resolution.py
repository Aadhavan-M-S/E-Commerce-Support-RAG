"""
Resolution Agent
----------------
Uses ONLY the retrieved policy chunks to generate a grounded decision and
customer-ready response. Explicitly forbidden from inventing policy not
present in the retrieved context.

LLM backend: Ollama (llama3.2:latest by default, fully local).
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path
from typing import Any, Dict, List

sys.path.insert(0, str(Path(__file__).parent.parent))

from utils.llm import chat
from utils.logger import get_logger
from utils.models import Citation, Decision, ResolutionResult

log = get_logger("agent.resolution")

# ── Prompt ────────────────────────────────────────────────────────────────────

_SYSTEM_PROMPT = """You are an expert customer support resolution specialist for an e-commerce platform.

CRITICAL RULES:
1. Base your decision and rationale EXCLUSIVELY on the provided policy excerpts.
2. Do NOT invent, extrapolate, or assume any policy not explicitly stated in the excerpts.
3. Every claim in your rationale MUST be traceable to a specific policy excerpt.
4. If the policy excerpts are insufficient to make a clear decision, set decision to "escalate".
5. Your customer response must be professional, empathetic, and concise (3-5 sentences).

Respond with VALID JSON ONLY. No prose before or after. No markdown fences.

JSON schema:
{
  "decision": one of ["approve","deny","partial","escalate"],
  "confidence": float 0.0-1.0,
  "rationale": "internal policy-grounded reasoning (2-4 sentences)",
  "customer_response": "professional customer-facing message (3-5 sentences)",
  "citations": [
    {
      "doc_id": "string",
      "doc_title": "string",
      "section_id": "string",
      "section_header": "string",
      "chunk_text": "verbatim excerpt supporting this claim (max 200 chars)",
      "relevance_score": float
    }
  ],
  "internal_notes": "next steps, flags, follow-up actions"
}"""


def _format_context(chunks: List[dict]) -> str:
    if not chunks:
        return "(No policy excerpts retrieved. Cannot make a grounded decision.)"
    lines = []
    for i, c in enumerate(chunks, 1):
        lines.append(
            f"[{i}] Policy: {c['doc_title']} | Section: {c['section_header']}\n"
            f"    ID: {c['doc_id']} / {c['section_id']} | Score: {c['score']:.3f}\n"
            f"    Excerpt: {c['text'][:500]}"
        )
    return "\n\n".join(lines)


def _build_prompt(state: Dict[str, Any]) -> str:
    ticket_text = state.get("ticket_text", "")
    order_context = state.get("order_context", {})
    issue_type = state.get("issue_type", "other")
    chunks = state.get("retrieved_chunks", [])
    regen_count = state.get("regeneration_count", 0)
    compliance_feedback = state.get("compliance_feedback", "")

    ctx_lines = [
        f"  {k}: {v}"
        for k, v in order_context.items()
        if v not in (None, "", 0, 0.0, False, {})
    ]
    ctx_str = "\n".join(ctx_lines) if ctx_lines else "  (none)"

    regen_note = ""
    if regen_count > 0 and compliance_feedback:
        regen_note = (
            f"COMPLIANCE FEEDBACK (previous response was rejected - fix these issues):\n"
            f"{compliance_feedback}\n\n"
        )

    return (
        f"{regen_note}"
        f"CUSTOMER TICKET:\n\"\"\"\n{ticket_text}\n\"\"\"\n\n"
        f"ISSUE TYPE: {issue_type}\n\n"
        f"ORDER CONTEXT:\n{ctx_str}\n\n"
        f"POLICY EXCERPTS (use ONLY these to make your decision):\n"
        f"{_format_context(chunks)}\n\n"
        "Generate the resolution JSON now."
    )


# ── Node function ──────────────────────────────────────────────────────────────

def run_resolution(state: Dict[str, Any]) -> Dict[str, Any]:
    """LangGraph node: Resolution Agent."""
    t0 = time.time()
    regen = state.get("regeneration_count", 0)
    log.info("[Resolution] Ticket=%s regen=%d", state.get("ticket_id", "?"), regen)

    raw = ""
    try:
        raw = chat(_SYSTEM_PROMPT, _build_prompt(state))

        if "```" in raw:
            parts = raw.split("```")
            for part in parts:
                stripped = part.lstrip("json").strip()
                if stripped.startswith("{"):
                    raw = stripped
                    break

        data = json.loads(raw)

    except json.JSONDecodeError as exc:
        log.error("[Resolution] JSON parse error: %s | raw=%r", exc, raw[:300])
        data = _fallback_resolution()
    except Exception as exc:
        log.error("[Resolution] LLM call failed: %s", exc)
        data = _fallback_resolution()

    elapsed = time.time() - t0

    # Build typed citations
    raw_citations = data.get("citations", [])
    retrieved_map = {c["section_id"]: c for c in state.get("retrieved_chunks", [])}
    citations = []
    for rc in raw_citations:
        sec_id = rc.get("section_id", "")
        score = rc.get("relevance_score",
                       retrieved_map.get(sec_id, {}).get("score", 0.5))
        citations.append(Citation(
            doc_id=rc.get("doc_id", ""),
            doc_title=rc.get("doc_title", ""),
            section_id=sec_id,
            section_header=rc.get("section_header", ""),
            chunk_text=rc.get("chunk_text", "")[:500],
            relevance_score=float(score),
        ))

    result = ResolutionResult(
        decision=_coerce_decision(data.get("decision", "escalate")),
        rationale=data.get("rationale", ""),
        customer_response=data.get("customer_response", ""),
        citations=citations,
        internal_notes=data.get("internal_notes", ""),
        confidence=float(data.get("confidence", 0.5)),
    )

    log.info(
        "[Resolution] Done in %.2fs | decision=%s conf=%.2f citations=%d",
        elapsed, result.decision, result.confidence, len(result.citations),
    )

    trace_entry = {
        "agent": "resolution",
        "elapsed_s": round(elapsed, 2),
        "decision": result.decision,
        "confidence": result.confidence,
        "citations_count": len(result.citations),
        "regeneration_attempt": regen,
    }

    return {
        "decision": result.decision.value,
        "rationale": result.rationale,
        "customer_response": result.customer_response,
        "citations": [c.model_dump() for c in result.citations],
        "internal_notes": result.internal_notes,
        "resolution_confidence": result.confidence,
        "regeneration_count": regen,
        "agent_trace": state.get("agent_trace", []) + [trace_entry],
    }


# ── Helpers ───────────────────────────────────────────────────────────────────

def _coerce_decision(value: str) -> Decision:
    try:
        return Decision(value.lower())
    except ValueError:
        return Decision.ESCALATE


def _fallback_resolution() -> dict:
    return {
        "decision": "escalate",
        "confidence": 0.3,
        "rationale": "Unable to generate a policy-grounded resolution. Escalating for manual review.",
        "customer_response": (
            "Thank you for contacting us. We are reviewing your request and a "
            "specialist will follow up with you within one business day."
        ),
        "citations": [],
        "internal_notes": "Fallback triggered - LLM error or JSON parse failure.",
    }
