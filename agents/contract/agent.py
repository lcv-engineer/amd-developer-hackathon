import json
import re
import time
from core.ai import ask_ai
from core.components.agent_steps import render_agent_steps


def run_contract_agent(text: str, step_slot) -> dict:
    """3-step contract review: Extract structure → Flag risks → Write summary."""
    steps = [
        {"title": "Extract contract structure",
         "detail": "Identifying parties, obligations, duration, payment terms…", "status": "active"},
        {"title": "Flag risks and red-flag clauses",
         "detail": "Waiting on Step 1…",                                          "status": "pending"},
        {"title": "Write review summary with negotiation tips",
         "detail": "Waiting on Step 2…",                                          "status": "pending"},
    ]
    with step_slot.container():
        render_agent_steps(steps, title="Contract agent · live reasoning")

    t0 = time.perf_counter()
    struct_system = (
        "You are a contract analyst. Read the contract and reply with ONE line — no other text: "
        "PARTIES=<comma-separated>; TYPE=<service|employment|NDA|lease|other>; "
        "DURATION=<term or 'not specified'>; PAYMENT=<amount/terms or 'not specified'>"
    )
    meta = ask_ai(text, system=struct_system).strip().splitlines()[0][:220]
    steps[0].update(status="done", seconds=time.perf_counter() - t0, detail=meta or "Structure captured.")
    steps[1]["status"] = "active"
    steps[1]["detail"] = "Scanning for liability caps, penalty clauses, ambiguous terms…"
    with step_slot.container():
        render_agent_steps(steps, title="Contract agent · live reasoning")

    t1 = time.perf_counter()
    risk_system = (
        "You are a contract risk analyst. Output ONLY a valid JSON array — no prose, no code fences. "
        "Each element: {\"clause\": \"<short clause name>\", \"risk\": \"high|medium|low\", "
        "\"detail\": \"<one-sentence explanation>\", \"suggestion\": \"<one-sentence fix>\"}. "
        "Return [] if no risks found."
    )
    raw_risks = ask_ai(text, system=risk_system).strip()
    match = re.search(r'\[[\s\S]*\]', raw_risks)
    try:
        risks = json.loads(match.group(0)) if match else []
        if not isinstance(risks, list):
            risks = []
    except json.JSONDecodeError:
        risks = []
    high_count = sum(1 for r in risks if isinstance(r, dict) and r.get("risk") == "high")
    steps[1].update(
        status="done", seconds=time.perf_counter() - t1,
        detail=f"{len(risks)} issue(s) found — {high_count} high-risk.",
    )
    steps[2]["status"] = "active"
    steps[2]["detail"] = "Compiling review report with negotiation recommendations…"
    with step_slot.container():
        render_agent_steps(steps, title="Contract agent · live reasoning")

    t2 = time.perf_counter()
    summary_system = (
        "You are a senior contracts lawyer writing a review memo for a business client. "
        "Given a contract and a JSON list of flagged risks, write a clear review with four sections:\n"
        "1. **Contract Overview** — parties, type, key terms (2-3 bullets)\n"
        "2. **Key Obligations** — what each party must do (bullets)\n"
        "3. **Risk Analysis** — for each flagged risk: clause name, why it matters, recommended fix\n"
        "4. **Negotiation Recommendations** — top 3 changes to push for before signing\n"
        "Use markdown. Be direct and practical. No legal disclaimers."
    )
    risk_block = json.dumps(risks, indent=2) if risks else "(none flagged)"
    summary_prompt = f"Contract text:\n{text}\n\nFlagged risks:\n{risk_block}\n\nWrite the review memo."
    summary = ask_ai(summary_prompt, system=summary_system)
    steps[2].update(status="done", seconds=time.perf_counter() - t2,
                    detail="Review ready — see the right panel.")
    with step_slot.container():
        render_agent_steps(steps, title="Contract agent · live reasoning")

    return {"meta": meta, "risks": risks, "summary": summary}