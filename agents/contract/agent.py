import json

from core.ai import ask_ai
from core.agent_runner import Step, run_steps
from core.parsing import extract_json, first_line


STRUCT_SYSTEM = (
    "You are a contract analyst. Read the contract and reply with ONE line — no other text: "
    "PARTIES=<comma-separated>; TYPE=<service|employment|NDA|lease|other>; "
    "DURATION=<term or 'not specified'>; PAYMENT=<amount/terms or 'not specified'>"
)

RISK_SYSTEM = (
    "You are a contract risk analyst. Output ONLY a valid JSON array — no prose, no code fences. "
    "Each element: {\"clause\": \"<short clause name>\", \"risk\": \"high|medium|low\", "
    "\"detail\": \"<one-sentence explanation>\", \"suggestion\": \"<one-sentence fix>\"}. "
    "Return [] if no risks found."
)

SUMMARY_SYSTEM = (
    "You are a senior contracts lawyer writing a review memo for a business client. "
    "Given a contract and a JSON list of flagged risks, write a clear review with four sections:\n"
    "1. **Contract Overview** — parties, type, key terms (2-3 bullets)\n"
    "2. **Key Obligations** — what each party must do (bullets)\n"
    "3. **Risk Analysis** — for each flagged risk: clause name, why it matters, recommended fix\n"
    "4. **Negotiation Recommendations** — top 3 changes to push for before signing\n"
    "Use markdown. Be direct and practical. No legal disclaimers."
)


def _risk_detail(risks: list) -> str:
    high = sum(1 for r in risks if isinstance(r, dict) and r.get("risk") == "high")
    return f"{len(risks)} issue(s) found — {high} high-risk."


def run_contract_agent(text: str, step_slot) -> dict:
    """3-step contract review: Extract structure → Flag risks → Write summary."""

    def structure(prev):
        return first_line(ask_ai(text, system=STRUCT_SYSTEM), 220)

    def flag_risks(prev):
        return extract_json(ask_ai(text, system=RISK_SYSTEM), [])

    def write_memo(prev):
        risk_block = json.dumps(prev[1], indent=2) if prev[1] else "(none flagged)"
        prompt = (f"Contract text:\n{text}\n\nFlagged risks:\n{risk_block}\n\n"
                  f"Write the review memo.")
        return ask_ai(prompt, system=SUMMARY_SYSTEM)

    meta, risks, summary = run_steps(
        step_slot, "Contract agent · live reasoning",
        [
            Step("Extract contract structure",
                 "Identifying parties, obligations, duration, payment terms…",
                 structure, lambda r: r or "Structure captured."),
            Step("Flag risks and red-flag clauses",
                 "Scanning for liability caps, penalty clauses, ambiguous terms…",
                 flag_risks, _risk_detail),
            Step("Write review summary with negotiation tips",
                 "Compiling review report with negotiation recommendations…",
                 write_memo, lambda r: "Review ready — see the right panel."),
        ],
    )
    return {"meta": meta, "risks": risks, "summary": summary}
