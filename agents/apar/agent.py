from core.components.agent_steps import render_agent_steps
from agents.apar.steps import step_extract, step_match_po, step_detect_dup, step_route


_APAR_MANUAL_MINUTES = 12


def run_apar_agent(invoice_text: str, po_text: str, history_text: str,
                   approval_threshold: float, step_slot) -> dict:
    """4-step AP/AR agent: Extract → Match PO → Detect Duplicate → Route Approval."""
    steps = [
        {"title": "Extract invoice data",
         "detail": "Parsing vendor, invoice number, line items, due date, total…", "status": "active"},
        {"title": "Match against Purchase Order",
         "detail": "Waiting on Step 1…",                                            "status": "pending"},
        {"title": "Detect duplicate payments",
         "detail": "Waiting on Step 2…",                                            "status": "pending"},
        {"title": "Route for approval",
         "detail": "Waiting on Step 3…",                                            "status": "pending"},
    ]
    with step_slot.container():
        render_agent_steps(steps, title="AP/AR agent · live reasoning")

    invoice_data = step_extract(invoice_text, steps, step_slot)
    po_result    = step_match_po(invoice_data, po_text, steps, step_slot)
    dup_result   = step_detect_dup(invoice_data, history_text, steps, step_slot)
    route_result = step_route(invoice_data, po_result, dup_result, approval_threshold, steps, step_slot)

    return {
        "invoice_data":    invoice_data,
        "match_status":    po_result["match_status"],
        "mismatches":      po_result["mismatches"],
        "po_summary":      po_result["po_summary"],
        "dup_risk":        dup_result["dup_risk"],
        "dup_reason":      dup_result["dup_reason"],
        "dup_matched":     dup_result["dup_matched"],
        "decision":        route_result["decision"],
        "decision_reason": route_result["decision_reason"],
        "approval_email":  route_result["approval_email"],
        "currency":        invoice_data.get("currency", "USD") or "USD",
        "total_amount":    float(invoice_data.get("total_amount", 0) or 0),
        "vendor":          invoice_data.get("vendor", "Unknown Vendor"),
        "inv_number":      invoice_data.get("invoice_number", "N/A"),
        "due_date":        invoice_data.get("due_date", "Not specified"),
        "line_items":      invoice_data.get("line_items", []),
    }