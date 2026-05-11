import json
import re
import time
from core.ai import ask_ai
from core.components.agent_steps import render_agent_steps


def step_detect_dup(invoice_data: dict, history_text: str, steps: list, step_slot) -> dict:
    """Step 3 — Detect duplicate payments."""
    t2 = time.perf_counter()
    vendor     = invoice_data.get("vendor", "Unknown Vendor")
    inv_number = invoice_data.get("invoice_number", "N/A")
    total_amt  = float(invoice_data.get("total_amount", 0) or 0)

    if history_text.strip():
        dup_system = (
            "You are a fraud and duplicate-payment detector. "
            "Check if this invoice looks like a duplicate of any entry in the payment history. "
            "Reply with ONE JSON object — no prose:\n"
            "{\"duplicate_risk\": \"none|low|high\", \"reason\": str, "
            "\"matched_entry\": str}\n"
            "high = same vendor + same or very close amount within 30 days; "
            "low = same vendor, different amount or older date; none = no match found."
        )
        dup_prompt = (
            f"Invoice: Vendor={vendor}, Number={inv_number}, Total={total_amt}, Date={invoice_data.get('invoice_date','')}\n\n"
            f"Payment history:\n{history_text}"
        )
        raw_dup = ask_ai(dup_prompt, system=dup_system).strip()
        dup_obj = re.search(r'\{[\s\S]*\}', raw_dup)
        try:
            dup_result = json.loads(dup_obj.group(0)) if dup_obj else {}
        except json.JSONDecodeError:
            dup_result = {}
        dup_risk    = dup_result.get("duplicate_risk", "none")
        dup_reason  = dup_result.get("reason", "No duplicate found.")
        dup_matched = dup_result.get("matched_entry", "")
    else:
        dup_risk    = "none"
        dup_reason  = "No payment history provided — skipping duplicate check."
        dup_matched = ""

    steps[2].update(
        status="done", seconds=time.perf_counter() - t2,
        detail=f"Duplicate risk: {dup_risk.upper()} · {dup_reason[:140]}",
    )

    return {"dup_risk": dup_risk, "dup_reason": dup_reason, "dup_matched": dup_matched}


def step_route(invoice_data: dict, po_result: dict, dup_result: dict,
               threshold: float, steps: list, step_slot) -> dict:
    """Step 4 — Route for approval and draft notification email."""
    t3 = time.perf_counter()
    currency   = invoice_data.get("currency", "USD") or "USD"
    total_amt  = float(invoice_data.get("total_amount", 0) or 0)
    vendor     = invoice_data.get("vendor", "Unknown Vendor")
    inv_number = invoice_data.get("invoice_number", "N/A")
    due_date   = invoice_data.get("due_date", "Not specified")

    steps[3]["status"] = "active"
    steps[3]["detail"] = f"Evaluating approval route (threshold: {currency} {threshold:,.2f})…"
    with step_slot.container():
        render_agent_steps(steps, title="AP/AR agent · live reasoning")

    has_high_mismatch = po_result.get("high_mismatches", 0) > 0
    has_dup_risk      = dup_result.get("dup_risk") == "high"
    over_threshold    = total_amt > threshold

    if has_high_mismatch or has_dup_risk:
        decision = "HOLD"
        decision_reason = (
            ("High-risk PO mismatch detected. " if has_high_mismatch else "") +
            ("Possible duplicate payment. " if has_dup_risk else "")
        ).strip()
    elif over_threshold:
        decision = "ESCALATE"
        decision_reason = f"Invoice total ({currency} {total_amt:,.2f}) exceeds approval threshold ({currency} {threshold:,.2f}). Manager approval required."
    else:
        decision = "APPROVE"
        decision_reason = f"All checks passed. Amount within auto-approval limit ({currency} {threshold:,.2f})."

    email_system = "You are an AP specialist. Write a short internal email (under 80 words) for this AP decision. Output ONLY the email body."
    email_context = f"Decision: {decision}\nVendor: {vendor}\nInvoice: {inv_number}\nAmount: {currency} {total_amt:,.2f}\nDue: {due_date}\nReason: {decision_reason}\nWrite the notification email."
    approval_email = ask_ai(email_context, system=email_system)

    steps[3].update(
        status="done", seconds=time.perf_counter() - t3,
        detail=f"Decision: {decision} · {decision_reason[:120]}",
    )
    with step_slot.container():
        render_agent_steps(steps, title="AP/AR agent · live reasoning")

    return {"decision": decision, "decision_reason": decision_reason, "approval_email": approval_email}