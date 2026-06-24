"""
Evaluation harness.

Runs all 20 test cases through the agent pipeline and computes:
  - citation_coverage        : fraction of responses with at least one citation
  - unsupported_claim_rate   : fraction of responses with compliance failures
  - escalation_accuracy      : fraction where escalate decision matches expected
  - decision_accuracy        : fraction where decision matches expected (approx.)
  - avg_chunks_retrieved     : average retrieved chunks per ticket
  - avg_latency_s            : average end-to-end latency

Usage:
    python eval/evaluate.py [--limit N] [--output results.json]
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path
from typing import Any, Dict, List

sys.path.insert(0, str(Path(__file__).parent.parent))


def _check_ollama() -> None:
    from utils.llm import check_ollama
    ok, msg = check_ollama()
    if not ok:
        print(f"ERROR: {msg}", file=sys.stderr)
        sys.exit(1)
    print(f"  {msg}")


def _run_single(graph: Any, tc: Dict[str, Any]) -> Dict[str, Any]:
    from graph.workflow import run_ticket
    t0 = time.time()
    result = run_ticket(
        graph,
        ticket_id=tc["id"],
        ticket_text=tc["ticket_text"],
        order_context=tc["order_context"],
    )
    elapsed = time.time() - t0
    result["_eval_elapsed_s"] = round(elapsed, 2)
    result["_expected_decision"] = tc.get("expected_decision")
    result["_expected_issue"] = tc.get("expected_issue")
    result["_category"] = tc["category"]
    result["_description"] = tc["description"]
    return result


def compute_metrics(results: List[Dict[str, Any]]) -> Dict[str, Any]:
    n = len(results)
    if n == 0:
        return {}

    citation_hits = sum(1 for r in results if r.get("citations"))
    unsupported_hits = sum(1 for r in results if not r.get("compliance_passed", True))
    escalation_correct = sum(
        1 for r in results
        if r.get("_expected_decision") == "escalate" and r.get("decision") == "escalate"
    )
    escalation_total = sum(
        1 for r in results if r.get("_expected_decision") == "escalate"
    )
    decision_correct = sum(
        1 for r in results
        if r.get("_expected_decision") and r.get("decision") == r.get("_expected_decision")
    )
    decision_total = sum(1 for r in results if r.get("_expected_decision"))

    avg_chunks = (
        sum(len(r.get("retrieved_chunks", [])) for r in results) / n
    )
    avg_latency = (
        sum(r.get("_eval_elapsed_s", 0) for r in results) / n
    )
    avg_regen = (
        sum(r.get("regeneration_count", 0) for r in results) / n
    )

    # Per-category breakdown
    categories = {}
    for r in results:
        cat = r.get("_category", "unknown")
        categories.setdefault(cat, {"total": 0, "correct": 0})
        categories[cat]["total"] += 1
        if r.get("_expected_decision") and r.get("decision") == r.get("_expected_decision"):
            categories[cat]["correct"] += 1

    return {
        "total_cases": n,
        "citation_coverage":      round(citation_hits / n, 3),
        "unsupported_claim_rate": round(unsupported_hits / n, 3),
        "escalation_accuracy":    round(escalation_correct / max(1, escalation_total), 3),
        "decision_accuracy":      round(decision_correct / max(1, decision_total), 3),
        "avg_chunks_retrieved":   round(avg_chunks, 2),
        "avg_latency_s":          round(avg_latency, 2),
        "avg_regen_count":        round(avg_regen, 3),
        "per_category": {
            cat: {
                "accuracy": round(v["correct"] / v["total"], 3),
                "total": v["total"],
            }
            for cat, v in categories.items()
        },
    }


def print_report(metrics: Dict[str, Any], results: List[Dict[str, Any]]) -> None:
    sep = "=" * 68
    print(f"\n{sep}")
    print("  EVALUATION REPORT")
    print(sep)
    print(f"  Total cases evaluated   : {metrics['total_cases']}")
    print(f"  Citation coverage        : {metrics['citation_coverage']*100:.1f}%")
    print(f"  Unsupported claim rate   : {metrics['unsupported_claim_rate']*100:.1f}%")
    print(f"  Escalation accuracy      : {metrics['escalation_accuracy']*100:.1f}%")
    print(f"  Decision accuracy        : {metrics['decision_accuracy']*100:.1f}%")
    print(f"  Avg chunks retrieved     : {metrics['avg_chunks_retrieved']}")
    print(f"  Avg pipeline latency     : {metrics['avg_latency_s']:.2f}s")
    print(f"  Avg regen attempts       : {metrics['avg_regen_count']:.3f}")
    print(f"\n  Per-category accuracy:")
    for cat, data in metrics["per_category"].items():
        print(f"    {cat:<18} {data['accuracy']*100:.0f}%  ({data['total']} cases)")
    print(f"\n{sep}")
    print("  Per-case results:")
    print(f"  {'ID':<10} {'Category':<14} {'Expected':<10} {'Got':<10} {'Cite':<5} {'Comply':<8} {'Elapsed'}")
    print(f"  {'-'*68}")
    for r in results:
        tc_id    = r.get("ticket_id", "?")
        cat      = r.get("_category", "?")[:13]
        expected = (r.get("_expected_decision") or "?")[:9]
        got      = (r.get("decision") or "?")[:9]
        cited    = "Y" if r.get("citations") else "N"
        comply   = "PASS" if r.get("compliance_passed", True) else "FAIL"
        elapsed  = r.get("_eval_elapsed_s", 0)
        match    = "+" if got == expected else " "
        print(f"  {match}{tc_id:<9} {cat:<14} {expected:<10} {got:<10} {cited:<5} {comply:<8} {elapsed:.1f}s")
    print(sep + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate the agent pipeline")
    parser.add_argument("--limit", type=int, default=0, help="Run only first N cases")
    parser.add_argument("--output", type=str, default="", help="Save JSON results to file")
    args = parser.parse_args()

    _check_ollama()

    from eval.test_cases import TEST_CASES
    from graph.workflow import initialise_system

    cases = TEST_CASES[: args.limit] if args.limit else TEST_CASES
    print(f"Initialising system...")
    graph = initialise_system()

    print(f"Running {len(cases)} test cases...\n")
    results = []
    for i, tc in enumerate(cases, 1):
        print(f"  [{i}/{len(cases)}] {tc['id']} – {tc['description'][:55]}")
        try:
            result = _run_single(graph, tc)
            results.append(result)
            dec = result.get("decision", "?")
            exp = tc.get("expected_decision", "?")
            mark = "+" if dec == exp else "~"
            print(f"         {mark} decision={dec}  expected={exp}  "
                  f"elapsed={result['_eval_elapsed_s']}s")
        except Exception as exc:
            print(f"         ERROR: {exc}")
            results.append({"ticket_id": tc["id"], "_category": tc["category"],
                             "_expected_decision": tc.get("expected_decision"),
                             "_eval_elapsed_s": 0, "decision": "error",
                             "citations": [], "compliance_passed": False,
                             "_description": tc["description"]})

    metrics = compute_metrics(results)
    print_report(metrics, results)

    if args.output:
        out_path = Path(args.output)
        out_path.write_text(
            json.dumps({"metrics": metrics, "results": results}, indent=2),
            encoding="utf-8"
        )
        print(f"Results saved to: {out_path.resolve()}")


if __name__ == "__main__":
    main()
