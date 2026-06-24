"""
Agentic RAG - E-Commerce Customer Support Resolution
Streamlit Dashboard

Royal color palette: deep navy (#0D1B3E), gold (#C9A84C), white (#FFFFFF), charcoal (#1C1C1C)
Premium serif/monospace aesthetic – no emojis.
"""

from __future__ import annotations

import json
import sys
import time
import uuid
from pathlib import Path
from typing import Any, Dict, Optional

import streamlit as st

sys.path.insert(0, str(Path(__file__).parent))

# ── Page config (must be first Streamlit call) ─────────────────────────────────
st.set_page_config(
    page_title="Support Resolution Engine",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── CSS ────────────────────────────────────────────────────────────────────────
ROYAL_CSS = """
<style>
  @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&family=Source+Sans+3:wght@300;400;600&family=Fira+Mono:wght@400;500&display=swap');

  /* ── Global ───────────────────────────────────────────────────────────────── */
  html, body, [data-testid="stAppViewContainer"] {
    background-color: #F8F7F4;
    color: #1C1C1C;
    font-family: 'Source Sans 3', sans-serif;
  }

  /* ── Sidebar ──────────────────────────────────────────────────────────────── */
  [data-testid="stSidebar"] {
    background-color: #0D1B3E;
    border-right: 3px solid #C9A84C;
  }
  [data-testid="stSidebar"] * {
    color: #F8F7F4 !important;
  }
  [data-testid="stSidebar"] .stTextInput > label,
  [data-testid="stSidebar"] .stTextArea > label,
  [data-testid="stSidebar"] .stSelectbox > label,
  [data-testid="stSidebar"] .stNumberInput > label,
  [data-testid="stSidebar"] .stCheckbox > label {
    color: #C9A84C !important;
    font-family: 'Playfair Display', serif;
    font-weight: 600;
    font-size: 0.82rem;
    letter-spacing: 0.08em;
    text-transform: uppercase;
  }

  /* ── Headings ─────────────────────────────────────────────────────────────── */
  h1, h2, h3 {
    font-family: 'Playfair Display', serif;
    color: #0D1B3E;
  }
  h1 { font-size: 1.9rem; border-bottom: 2px solid #C9A84C; padding-bottom: 0.4rem; }
  h2 { font-size: 1.35rem; margin-top: 1.5rem; }
  h3 { font-size: 1.1rem; color: #2A3F6F; }

  /* ── Primary button ───────────────────────────────────────────────────────── */
  .stButton > button[kind="primary"],
  .stButton > button {
    background-color: #C9A84C;
    color: #0D1B3E;
    font-family: 'Playfair Display', serif;
    font-weight: 700;
    font-size: 0.92rem;
    letter-spacing: 0.06em;
    border: none;
    padding: 0.55rem 1.8rem;
    border-radius: 2px;
    transition: background 0.2s;
  }
  .stButton > button:hover {
    background-color: #A88530;
    color: #FFFFFF;
  }

  /* ── Decision badge ───────────────────────────────────────────────────────── */
  .badge {
    display: inline-block;
    padding: 0.28rem 0.9rem;
    border-radius: 2px;
    font-family: 'Fira Mono', monospace;
    font-size: 0.82rem;
    font-weight: 500;
    letter-spacing: 0.12em;
    text-transform: uppercase;
  }
  .badge-approve  { background: #1A6B3A; color: #FFFFFF; }
  .badge-deny     { background: #8B1A1A; color: #FFFFFF; }
  .badge-partial  { background: #7A5C00; color: #FFFFFF; }
  .badge-escalate { background: #0D1B3E; color: #C9A84C; border: 1px solid #C9A84C; }

  /* ── Info cards ───────────────────────────────────────────────────────────── */
  .info-card {
    background: #FFFFFF;
    border-left: 4px solid #C9A84C;
    border-radius: 2px;
    padding: 1rem 1.25rem;
    margin-bottom: 1rem;
    box-shadow: 0 1px 4px rgba(13,27,62,0.08);
  }
  .info-card-label {
    font-family: 'Playfair Display', serif;
    font-size: 0.75rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #7A7060;
    margin-bottom: 0.3rem;
  }
  .info-card-value {
    font-size: 1.05rem;
    font-weight: 600;
    color: #0D1B3E;
  }

  /* ── Citation pill ────────────────────────────────────────────────────────── */
  .citation-pill {
    display: inline-block;
    background: #EEE9DC;
    border: 1px solid #C9A84C;
    border-radius: 2px;
    padding: 0.18rem 0.6rem;
    font-family: 'Fira Mono', monospace;
    font-size: 0.73rem;
    color: #5A4A20;
    margin: 0.15rem 0.2rem;
  }

  /* ── Customer response box ────────────────────────────────────────────────── */
  .response-box {
    background: #F0EDE6;
    border: 1px solid #D4C9A8;
    border-radius: 2px;
    padding: 1.2rem 1.4rem;
    font-family: 'Source Sans 3', sans-serif;
    font-size: 0.97rem;
    line-height: 1.65;
    color: #1C1C1C;
    white-space: pre-wrap;
  }

  /* ── Expander headers ─────────────────────────────────────────────────────── */
  .streamlit-expanderHeader {
    font-family: 'Playfair Display', serif;
    font-weight: 600;
    color: #0D1B3E;
    background: #FFFFFF;
    border: 1px solid #D4C9A8;
    border-radius: 2px;
  }

  /* ── Monospace blocks ─────────────────────────────────────────────────────── */
  code, pre {
    font-family: 'Fira Mono', monospace;
    font-size: 0.83rem;
    background: #EDEBE5;
    color: #1C1C1C;
  }

  /* ── Divider ──────────────────────────────────────────────────────────────── */
  hr { border-color: #D4C9A8; margin: 1.5rem 0; }

  /* ── Score bar ────────────────────────────────────────────────────────────── */
  .score-bar-wrap { margin-bottom: 0.6rem; }
  .score-bar-label {
    font-size: 0.75rem; color: #7A7060;
    font-family: 'Fira Mono', monospace;
  }
  .score-bar-bg {
    background: #E5E0D5; border-radius: 2px; height: 8px; width: 100%;
  }
  .score-bar-fill {
    height: 8px; border-radius: 2px; background: #C9A84C;
    transition: width 0.5s;
  }
</style>
"""
st.markdown(ROYAL_CSS, unsafe_allow_html=True)


# ── Session state helpers ──────────────────────────────────────────────────────

def _init_session():
    if "graph" not in st.session_state:
        st.session_state.graph = None
    if "result" not in st.session_state:
        st.session_state.result = None
    if "history" not in st.session_state:
        st.session_state.history = []
    if "initialising" not in st.session_state:
        st.session_state.initialising = False


def _load_system():
    from graph.workflow import initialise_system
    st.session_state.graph = initialise_system()


# ── Sidebar: system init + ticket input ───────────────────────────────────────

def _sidebar() -> Optional[Dict[str, Any]]:
    st.sidebar.markdown(
        "<h1 style='font-family:Playfair Display,serif;font-size:1.25rem;"
        "color:#C9A84C;margin-bottom:0.2rem;'>Support Resolution Engine</h1>"
        "<p style='font-size:0.75rem;color:#A8A098;margin-top:0;'>Agentic RAG  |  v1.0</p>",
        unsafe_allow_html=True,
    )
    st.sidebar.markdown("---")

    # ── Ollama health check ────────────────────────────────────────────────────
    from utils.llm import check_ollama
    ollama_ok, ollama_msg = check_ollama()
    if not ollama_ok:
        st.sidebar.markdown(
            f"<div style='background:#4A1010;border-left:3px solid #C9A84C;"
            f"padding:0.7rem;border-radius:2px;font-size:0.78rem;color:#F8D7A0;'>"
            f"<strong>Ollama not ready</strong><br/>"
            f"<pre style='font-size:0.72rem;white-space:pre-wrap;margin-top:0.4rem;'>"
            f"{ollama_msg}</pre></div>",
            unsafe_allow_html=True,
        )

    # ── System init ────────────────────────────────────────────────────────────
    if st.session_state.graph is None:
        st.sidebar.markdown(
            "<p style='color:#E8D5A0;font-size:0.85rem;'>System not initialised.</p>",
            unsafe_allow_html=True,
        )
        if st.sidebar.button("Initialize System", use_container_width=True, disabled=not ollama_ok):
            with st.spinner("Building policy index (first run: ~60 s)..."):
                try:
                    _load_system()
                    st.sidebar.success("Ready.")
                    st.rerun()
                except Exception as exc:
                    st.sidebar.error(f"Init failed: {exc}")
        return None

    status_color = "#5EBB82" if ollama_ok else "#E8A020"
    status_text  = "System ready." if ollama_ok else "System ready (Ollama offline)."
    st.sidebar.markdown(
        f"<p style='color:{status_color};font-size:0.8rem;'>{status_text}</p>",
        unsafe_allow_html=True,
    )
    st.sidebar.markdown("---")

    # ── Ticket input ───────────────────────────────────────────────────────────
    st.sidebar.markdown("### Ticket")
    ticket_text = st.sidebar.text_area(
        "Customer message",
        height=150,
        placeholder="Paste the customer's support message here...",
        key="ticket_text_input",
    )

    st.sidebar.markdown("---")
    st.sidebar.markdown("### Order Context")

    col1, col2 = st.sidebar.columns(2)
    order_id       = col1.text_input("Order ID",    placeholder="ORD-12345")
    customer_id    = col2.text_input("Customer ID", placeholder="CUS-00987")
    order_date     = col1.text_input("Order date",  placeholder="2024-11-10")
    delivery_date  = col2.text_input("Delivery dt", placeholder="2024-11-14")

    product_cat    = st.sidebar.text_input("Product category", placeholder="Electronics")
    product_name   = st.sidebar.text_input("Product name",     placeholder="Wireless Headphones")
    order_total    = st.sidebar.number_input("Order total ($)", min_value=0.0, value=0.0, step=0.01)
    payment_method = st.sidebar.selectbox("Payment method",
        ["", "Credit Card", "Debit Card", "PayPal", "BNPL", "Gift Card", "Store Credit"])
    shipping_method= st.sidebar.selectbox("Shipping method",
        ["", "Standard", "Expedited", "Same-Day", "Next-Day", "Free"])
    region         = st.sidebar.selectbox("Region",
        ["US", "Canada", "EU", "UK", "Australia", "Japan", "Other"])
    is_marketplace = st.sidebar.checkbox("Marketplace seller item")
    days_since_del = st.sidebar.number_input("Days since delivery", min_value=0, value=0, step=1)
    prev_returns   = st.sidebar.number_input("Previous returns (90d)", min_value=0, value=0, step=1)
    loyalty_tier   = st.sidebar.selectbox("Loyalty tier",
        ["standard", "silver", "gold", "platinum"])

    st.sidebar.markdown("---")
    run_btn = st.sidebar.button("Run Resolution", use_container_width=True)

    if run_btn and ticket_text.strip():
        order_context = {
            "order_id":         order_id,
            "customer_id":      customer_id,
            "order_date":       order_date,
            "delivery_date":    delivery_date,
            "product_category": product_cat,
            "product_name":     product_name,
            "order_total":      order_total,
            "payment_method":   payment_method,
            "shipping_method":  shipping_method,
            "region":           region,
            "is_marketplace":   is_marketplace,
            "days_since_delivery": days_since_del,
            "previous_returns": prev_returns,
            "loyalty_tier":     loyalty_tier,
        }
        return {"ticket_text": ticket_text.strip(), "order_context": order_context}

    if run_btn and not ticket_text.strip():
        st.sidebar.warning("Please enter a customer message.")

    return None


# ── Main panel helpers ─────────────────────────────────────────────────────────

def _badge(decision: str) -> str:
    cls = {
        "approve": "badge-approve",
        "deny":    "badge-deny",
        "partial": "badge-partial",
        "escalate":"badge-escalate",
    }.get(decision.lower(), "badge-escalate")
    return f'<span class="badge {cls}">{decision.upper()}</span>'


def _score_bar(label: str, score: float):
    pct = max(0, min(100, int(score * 100)))
    st.markdown(
        f'<div class="score-bar-wrap">'
        f'<div class="score-bar-label">{label} &nbsp; {pct}%</div>'
        f'<div class="score-bar-bg"><div class="score-bar-fill" style="width:{pct}%"></div></div>'
        f'</div>',
        unsafe_allow_html=True,
    )


def _info_card(label: str, value: str):
    st.markdown(
        f'<div class="info-card">'
        f'<div class="info-card-label">{label}</div>'
        f'<div class="info-card-value">{value}</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


# ── Result renderer ────────────────────────────────────────────────────────────

def _render_result(result: Dict[str, Any]):
    decision     = result.get("decision", "escalate")
    confidence   = result.get("confidence", 0.0)
    issue_type   = result.get("issue_type", "other")
    priority     = result.get("priority", "normal")
    escalated    = result.get("escalated", False)
    compliance   = result.get("compliance_passed", False)
    regen        = result.get("regeneration_count", 0)
    citations    = result.get("citations", [])
    chunks       = result.get("retrieved_chunks", [])
    trace        = result.get("agent_trace", [])

    # ── Top row: decision + metadata ───────────────────────────────────────────
    st.markdown(f"## Resolution &nbsp; {_badge(decision)}", unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    with c1: _info_card("Issue Type", issue_type.replace("_", " ").title())
    with c2: _info_card("Priority",   priority.title())
    with c3: _info_card("Escalated",  "Yes" if escalated else "No")
    with c4: _info_card("Regen Attempts", str(regen))

    # ── Confidence bars ────────────────────────────────────────────────────────
    st.markdown("#### Confidence Scores")
    col_a, col_b = st.columns(2)
    with col_a:
        _score_bar("Triage Confidence",     float(confidence))
        _score_bar("Resolution Confidence", float(result.get("resolution_confidence", 0.0)))
    with col_b:
        avg_retrieval = (
            sum(c.get("score", 0) for c in chunks) / len(chunks) if chunks else 0.0
        )
        _score_bar("Avg Retrieval Score",  avg_retrieval)
        _score_bar("Citation Coverage",
            min(1.0, len(citations) / max(1, len(chunks))))

    st.markdown("---")

    # ── Clarifying questions ───────────────────────────────────────────────────
    cqs = result.get("clarifying_questions", [])
    if cqs:
        st.markdown("#### Clarifying Questions Sent to Customer")
        for i, q in enumerate(cqs, 1):
            st.markdown(f"**{i}.** {q}")
        st.markdown("---")

    # ── Customer response ──────────────────────────────────────────────────────
    st.markdown("#### Customer Response")
    cr = result.get("customer_response", "")
    st.markdown(f'<div class="response-box">{cr}</div>', unsafe_allow_html=True)

    st.markdown("---")

    # ── Rationale ─────────────────────────────────────────────────────────────
    st.markdown("#### Internal Rationale")
    rat = result.get("rationale", "")
    st.info(rat or "_No rationale generated._")

    # ── Internal notes ─────────────────────────────────────────────────────────
    notes = result.get("internal_notes", "")
    if notes:
        st.markdown("#### Internal Notes / Next Steps")
        st.warning(notes)

    # ── Citations ──────────────────────────────────────────────────────────────
    st.markdown("---")
    st.markdown(f"#### Policy Citations &nbsp; `{len(citations)} referenced`", unsafe_allow_html=True)
    if citations:
        for cit in citations:
            pills = (
                f'<span class="citation-pill">{cit.get("doc_id","")}</span>'
                f'<span class="citation-pill">{cit.get("section_id","")}</span>'
            )
            score_pct = int(float(cit.get("relevance_score", 0)) * 100)
            st.markdown(
                f'{pills} &nbsp; **{cit.get("doc_title","")}** — {cit.get("section_header","")}'
                f' &nbsp; <span style="font-family:Fira Mono,monospace;font-size:0.75rem;'
                f'color:#7A7060;">score: {score_pct}%</span>',
                unsafe_allow_html=True,
            )
            with st.expander("View excerpt"):
                st.markdown(
                    f'<pre style="white-space:pre-wrap;font-size:0.8rem;">'
                    f'{cit.get("chunk_text","")[:600]}</pre>',
                    unsafe_allow_html=True,
                )
    else:
        st.markdown("_No citations returned._")

    # ── Compliance status ──────────────────────────────────────────────────────
    st.markdown("---")
    st.markdown("#### Compliance Audit")
    if compliance:
        st.success("Compliance check passed — all claims are policy-grounded.")
    else:
        st.error(
            "Compliance check did not pass.\n\n"
            + result.get("compliance_feedback", "")
        )
        unsupported = result.get("unsupported_claims", [])
        if unsupported:
            st.markdown("**Unsupported claims:**")
            for uc in unsupported:
                st.markdown(f"- {uc}")

    # ── Retrieved documents ────────────────────────────────────────────────────
    st.markdown("---")
    with st.expander(f"Retrieved Policy Chunks ({len(chunks)})"):
        if chunks:
            for i, ch in enumerate(chunks, 1):
                st.markdown(
                    f"**{i}. {ch.get('doc_title','')}** — {ch.get('section_header','')}"
                    f"  `score: {float(ch.get('score',0)):.3f}`"
                )
                st.markdown(
                    f'<div style="background:#F0EDE6;padding:0.7rem;border-radius:2px;'
                    f'font-size:0.82rem;font-family:Fira Mono,monospace;white-space:pre-wrap;">'
                    f'{ch.get("text","")[:500]}</div>',
                    unsafe_allow_html=True,
                )
                st.markdown("")
        else:
            st.markdown("_No chunks retrieved._")

    # ── Agent trace ────────────────────────────────────────────────────────────
    with st.expander("Agent Execution Trace"):
        for step in trace:
            agent = step.get("agent", "?")
            elapsed = step.get("elapsed_s", 0)
            st.markdown(
                f'<div style="border-left:3px solid #C9A84C;padding:0.5rem 0.8rem;'
                f'margin-bottom:0.5rem;background:#FFFFFF;">'
                f'<span style="font-family:Fira Mono,monospace;font-weight:500;">{agent.upper()}</span>'
                f' &nbsp; <span style="color:#7A7060;font-size:0.82rem;">{elapsed:.2f}s</span><br/>'
                f'<pre style="font-size:0.78rem;margin-top:0.3rem;">'
                f'{json.dumps({k:v for k,v in step.items() if k not in ("agent","elapsed_s")}, indent=2)}'
                f'</pre></div>',
                unsafe_allow_html=True,
            )

    # ── Full JSON (debug) ──────────────────────────────────────────────────────
    with st.expander("Full State JSON (debug)"):
        st.json({k: v for k, v in result.items() if k != "agent_trace"})


# ── Main ───────────────────────────────────────────────────────────────────────

def main():
    _init_session()

    # Header
    st.markdown(
        "<h1>E-Commerce Customer Support Resolution Engine</h1>"
        "<p style='color:#5A5040;font-size:0.9rem;margin-top:1rem;'>"
        "Multi-agent RAG system  |  Policy-grounded decisions  |  Zero hallucination</p>",
        unsafe_allow_html=True,
    )

    payload = _sidebar()

    if payload is None and st.session_state.result is None:
        if st.session_state.graph is None:
            # Welcome screen
            st.markdown("---")
            c1, c2 = st.columns([2, 1])
            with c1:
                st.markdown("""
### Getting Started

1. **Start Ollama** — run `ollama serve` in a terminal, then `ollama pull llama3.2:latest`.

2. **Initialize System** — click the button in the left sidebar.
   This generates the 30-document policy corpus and builds the FAISS vector index (~60 seconds on first run).

3. **Enter a ticket** — paste the customer's message into the text area.

4. **Fill order context** — provide as much order metadata as available.

5. **Run Resolution** — the four-agent pipeline executes and returns a fully grounded decision.

---

### Agent Pipeline

| Agent | Role |
|---|---|
| **Triage** | Classifies issue type, detects missing info, generates clarifying questions |
| **Policy Retriever** | Queries FAISS vector store, returns top-5 policy chunks with citations |
| **Resolution** | Produces decision + customer response grounded exclusively in retrieved policy |
| **Compliance** | Audits all claims against retrieved context; triggers regeneration if hallucination detected |
                """)
            with c2:
                st.markdown("""
### Supported Issue Types

- Return & Exchange
- Refund Processing
- Shipping & Delivery
- Damaged / Defective Items
- Order Cancellation
- Lost Packages
- Promotions & Coupons
- Subscriptions
- Marketplace Orders
- Regional Policies (US / CA / EU / APAC)
                """)
        else:
            st.markdown("---")
            st.markdown(
                "<p style='color:#5A5040;'>System ready. Enter a ticket in the sidebar and click "
                "<strong>Run Resolution</strong>.</p>",
                unsafe_allow_html=True,
            )
        return

    # Run the graph
    if payload is not None and st.session_state.graph is not None:
        ticket_id = f"TKT-{uuid.uuid4().hex[:8].upper()}"
        with st.status("Processing ticket through agent pipeline...", expanded=True) as status:
            st.write(f"Ticket ID: `{ticket_id}`")
            st.write("Running Triage Agent...")
            t0 = time.time()
            try:
                from graph.workflow import run_ticket
                result = run_ticket(
                    st.session_state.graph,
                    ticket_id=ticket_id,
                    ticket_text=payload["ticket_text"],
                    order_context=payload["order_context"],
                )
                elapsed = time.time() - t0
                st.write(f"Pipeline complete in {elapsed:.1f}s.")
                status.update(label="Resolution complete.", state="complete", expanded=False)
            except Exception as exc:
                st.error(f"Pipeline error: {exc}")
                status.update(label="Error during processing.", state="error")
                return

        st.session_state.result = result
        st.session_state.history.append(
            {"ticket_id": ticket_id, "decision": result.get("decision","?"), "elapsed": elapsed}
        )

    # Render result
    if st.session_state.result:
        st.markdown("---")
        _render_result(st.session_state.result)

    # History in sidebar
    if st.session_state.history:
        st.sidebar.markdown("---")
        st.sidebar.markdown("### Session History")
        for item in reversed(st.session_state.history[-8:]):
            badge_color = {"approve":"#1A6B3A","deny":"#8B1A1A","partial":"#7A5C00"}.get(
                item["decision"], "#0D1B3E")
            st.sidebar.markdown(
                f'<div style="margin-bottom:0.4rem;font-size:0.78rem;">'
                f'<code>{item["ticket_id"]}</code> &nbsp;'
                f'<span style="background:{badge_color};color:#FFF;padding:0.1rem 0.4rem;'
                f'border-radius:2px;font-size:0.7rem;">{item["decision"].upper()}</span>'
                f' &nbsp; {item["elapsed"]:.1f}s</div>',
                unsafe_allow_html=True,
            )


if __name__ == "__main__":
    main()
