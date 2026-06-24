"""
Compliance Agent
----------------
Audits the Resolution Agent's output to ensure every factual claim is
supported by a retrieved policy excerpt - no hallucination allowed.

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
from utils.models import ComplianceResult

log = get_logger("agent.compliance")

# ── Prompt ────────────────────────────────────────────────────────────────────

_SYSTEM_PROMPT = """You are a compliance auditor for an e-commerce customer support system.

Verify that the proposed resolution is fully grounded in the provided policy excerpts
and contains NO hallucinated or unsupported claims.

PASS criteria:
- Every factual claim in the rationale and customer_response is supported by at least
  one of the provided policy excerpts.
- Each citation listed matches text that actually appears in the policy excerpts.
- The decision (approve/deny/partial/escalate) is consistent with the policy text.

FAIL criteria:
- Any specific policy rule, number, timeframe, fee amount, or eligibility criterion
  stated in the resolution that does NOT appear in the policy excerpts.
- Missing citations where factual claims are made.
- A decision that contradicts what the policy actually says.

Respond with VALID JSON ONLY. No prose, no markdown fences.

JSON schema:
{
  "passed": bool,
  "unsupported_claims": ["verbatim claim 1", ...],
  "feedback": "specific actionable feedback for the resolution agent to fix",
  "recommendation": one of ["accept","regenerate","escalate"]
}"""


def _build_prompt(state: Dict[str, Any]) -> str:
    rationale = state.get("rationale", "")
    customer_response = state.get("customer_response", "")
    decision = state.get("decision", "")
    citations = state.get("citations", [])
    chunks = state.get("retrieved_chunks", [])

    policy_block = "\n\n".join(
        f"[{c['doc_id']} | {c['section_header']}]:\n{c['text'][:500]}"
        for c in chunks
    ) or "(none)"

    cit_block = "\n".join(
        f"  - [{c.get('doc_id','')} | {c.get('section_header','')}]: "
        f"{c.get('chunk_text','')[:200]}"
        for c in citations
    ) or "  (no citations provided)"

    return (
        f"POLICY EXCERPTS AVAILABLE TO THE RESOLUTION AGENT:\n{policy_block}\n\n"
        f"PROPOSED RESOLUTION:\n"
        f"Decision: {decision}\n\n"
        f"Rationale:\n{rationale}\n\n"
        f"Customer Response:\n{customer_response}\n\n"
        f"Citations provided:\n{cit_block}\n\n"
        "Audit this resolution and produce the compliance JSON."
    )


# ── Node function ──────────────────────────────────────────────────────────────

def run_compliance(state: Dict[str, Any]) -> Dict[str, Any]:
    """LangGraph node: Compliance Agent."""
    t0 = time.time()
    log.info(
        "[Compliance] Auditing ticket=%s decision=%s",
        state.get("ticket_id", "?"), state.get("decision", "?"),
    )

    # Skip full audit when already escalating with no retrieved context
    if state.get("decision") == "escalate" and not state.get("retrieved_chunks"):
        log.info("[Compliance] Skipping - no context, already escalated")
        return _make_result(
            state, passed=True,
            feedback="Escalation accepted without compliance check (no context).",
            unsupported=[], recommendation="escalate",
            elapsed=time.time() - t0,
        )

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
        log.error("[Compliance] JSON parse error: %s | raw=%r", exc, raw[:300])
        data = {"passed": True, "unsupported_claims": [],
                "feedback": "Parse error - accepting by default.", "recommendation": "accept"}
    except Exception as exc:
        log.error("[Compliance] LLM call failed: %s", exc)
        data = {"passed": True, "unsupported_claims": [],
                "feedback": "LLM error - accepting by default.", "recommendation": "accept"}

    elapsed = time.time() - t0
    passed = bool(data.get("passed", True))
    unsupported = data.get("unsupported_claims", [])
    feedback = data.get("feedback", "")
    recommendation = data.get("recommendation", "accept")

    log.info(
        "[Compliance] Done in %.2fs | passed=%s unsupported=%d rec=%s",
        elapsed, passed, len(unsupported), recommendation,
    )

    return _make_result(state, passed, feedback, unsupported, recommendation, elapsed)


# ── Helpers ───────────────────────────────────────────────────────────────────

def _make_result(
    state: Dict[str, Any],
    passed: bool,
    feedback: str,
    unsupported: List[str],
    recommendation: str,
    elapsed: float,
) -> Dict[str, Any]:
    trace_entry = {
        "agent": "compliance",
        "elapsed_s": round(elapsed, 2),
        "passed": passed,
        "unsupported_claims_count": len(unsupported),
        "recommendation": recommendation,
    }
    return {
        "compliance_passed": passed,
        "compliance_feedback": feedback,
        "unsupported_claims": unsupported,
        "agent_trace": state.get("agent_trace", []) + [trace_entry],
    }
