import time
from core.components.agent_steps import render_agent_steps
from agents.invoice.parser import parse_items_from_text


def run_invoice_agent(text: str, currency: str, step_slot) -> list[dict]:
    """3-step invoice agent: Extract → Validate → Finalize."""
    steps = [
        {"title": "Extract structured items from your description",
         "detail": "Parsing services, quantities, and rates…",     "status": "active"},
        {"title": "Validate quantities, rates, and totals",
         "detail": "Waiting on Step 1…",                            "status": "pending"},
        {"title": "Assemble invoice-ready rows",
         "detail": "Waiting on Step 2…",                            "status": "pending"},
    ]
    with step_slot.container():
        render_agent_steps(steps, title="Invoice agent · live reasoning")

    # ── Step 1 — Extract ─────────────────────────────────────────────
    t0 = time.perf_counter()
    parsed = parse_items_from_text(text, currency)
    steps[0].update(status="done", seconds=time.perf_counter() - t0,
                    detail=f"Identified {len(parsed)} candidate item(s) from free text.")
    steps[1]["status"] = "active"
    steps[1]["detail"] = "Running deterministic checks (qty > 0, rate ≥ 0, no blanks)…"
    with step_slot.container():
        render_agent_steps(steps, title="Invoice agent · live reasoning")

    # ── Step 2 — Validate ─────────────────────────────────────────────
    t1 = time.perf_counter()
    validated, issues = [], []
    for item in parsed:
        desc = item.get("description", "").strip()
        qty  = float(item.get("qty",  0) or 0)
        rate = float(item.get("rate", 0) or 0)
        if not desc:
            issues.append("blank description skipped")
            continue
        if qty <= 0:
            qty = 1.0
            issues.append(f"'{desc}': qty defaulted to 1")
        if rate < 0:
            rate = 0.0
            issues.append(f"'{desc}': negative rate clamped to 0")
        validated.append({"description": desc, "qty": round(qty, 2),
                          "rate": round(rate, 2), "total": round(qty * rate, 2)})

    detail2 = f"{len(validated)} valid · " + ("; ".join(issues[:2]) if issues else "all checks passed cleanly")
    steps[1].update(status="done", seconds=time.perf_counter() - t1, detail=detail2)
    steps[2]["status"] = "active"
    steps[2]["detail"] = "Writing validated rows into the invoice form…"
    with step_slot.container():
        render_agent_steps(steps, title="Invoice agent · live reasoning")

    # ── Step 3 — Finalize ─────────────────────────────────────────────
    t2 = time.perf_counter()
    steps[2].update(status="done", seconds=time.perf_counter() - t2,
                    detail=f"{len(validated)} row(s) ready — review and click Preview Invoice.")
    with step_slot.container():
        render_agent_steps(steps, title="Invoice agent · live reasoning")
    return validated