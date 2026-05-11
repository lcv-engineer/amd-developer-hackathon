import json
import re
import time
from core.ai import ask_ai
from core.components.agent_steps import render_agent_steps


def step_extract(invoice_text: str, steps: list, step_slot) -> dict:
    """Step 1 — Extract invoice data from text."""
    t0 = time.perf_counter()
    extract_system = (
        "You are an accounts payable specialist. Extract structured data from the invoice text. "
        "Output ONLY a valid JSON object — no prose, no markdown, no code fences.\n"
        "Schema: {\"vendor\": str, \"invoice_number\": str, \"invoice_date\": str, "
        "\"due_date\": str, \"line_items\": [{\"description\": str, \"qty\": float, \"unit_price\": float, \"total\": float}], "
        "\"subtotal\": float, \"tax\": float, \"total_amount\": float, \"currency\": str, \"payment_terms\": str}\n"
        "Use empty string for missing text fields and 0.0 for missing numbers."
    )
    raw_extract = ask_ai(invoice_text, system=extract_system).strip()
    match = re.search(r'\{[\s\S]*\}', raw_extract)
    try:
        invoice_data = json.loads(match.group(0)) if match else {}
    except json.JSONDecodeError:
        invoice_data = {}

    vendor      = invoice_data.get("vendor", "Unknown Vendor")
    inv_number  = invoice_data.get("invoice_number", "N/A")
    total_amt   = float(invoice_data.get("total_amount", 0) or 0)
    currency    = invoice_data.get("currency", "USD") or "USD"
    due_date    = invoice_data.get("due_date", "Not specified")

    steps[0].update(
        status="done", seconds=time.perf_counter() - t0,
        detail=f"Vendor: {vendor} · Invoice: {inv_number} · Total: {currency} {total_amt:,.2f} · Due: {due_date}",
    )
    steps[1]["status"] = "active"
    steps[1]["detail"] = "Comparing vendor, amounts, and line items against PO…"
    with step_slot.container():
        render_agent_steps(steps, title="AP/AR agent · live reasoning")

    return invoice_data


def step_match_po(invoice_data: dict, po_text: str, steps: list, step_slot) -> dict:
    """Step 2 — Match invoice against Purchase Order."""
    t1 = time.perf_counter()
    if po_text.strip():
        po_system = (
            "You are an AP auditor performing 3-way invoice-to-PO matching. "
            "Compare the invoice data against the PO and reply with ONE JSON object — no prose:\n"
            "{\"match_status\": \"match|partial|mismatch\", \"mismatches\": ["
            "{\"field\": str, \"invoice_value\": str, \"po_value\": str, \"severity\": \"high|medium|low\"}], "
            "\"summary\": str}\n"
            "severity: high = amount discrepancy, wrong vendor; medium = quantity diff; low = description wording"
        )
        po_prompt = (
            f"Invoice data:\n{json.dumps(invoice_data, indent=2)}\n\n"
            f"Purchase Order:\n{po_text}"
        )
        raw_po = ask_ai(po_prompt, system=po_system).strip()
        match_obj = re.search(r'\{[\s\S]*\}', raw_po)
        try:
            po_result = json.loads(match_obj.group(0)) if match_obj else {}
        except json.JSONDecodeError:
            po_result = {}
        match_status = po_result.get("match_status", "match")
        mismatches   = po_result.get("mismatches", [])
        po_summary   = po_result.get("summary", "PO comparison complete.")
        high_mismatches = sum(1 for m in mismatches if isinstance(m, dict) and m.get("severity") == "high")
    else:
        match_status    = "no_po"
        mismatches      = []
        po_summary      = "No PO provided — skipping PO matching."
        high_mismatches = 0

    steps[1].update(
        status="done", seconds=time.perf_counter() - t1,
        detail=po_summary[:180] if po_summary else "PO check complete.",
    )
    steps[2]["status"] = "active"
    steps[2]["detail"] = "Scanning payment history for same vendor + amount + date range…"
    with step_slot.container():
        render_agent_steps(steps, title="AP/AR agent · live reasoning")

    return {
        "match_status":    match_status,
        "mismatches":      mismatches,
        "po_summary":      po_summary,
        "high_mismatches": high_mismatches,
    }