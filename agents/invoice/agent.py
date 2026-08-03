from core.agent_runner import Step, run_steps
from agents.invoice.parser import parse_items_from_text


def _validate(parsed: list) -> tuple[list, list]:
    """Deterministic checks — qty > 0, rate >= 0, no blank descriptions."""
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
    return validated, issues


def _validation_detail(result: tuple) -> str:
    validated, issues = result
    tail = "; ".join(issues[:2]) if issues else "all checks passed cleanly"
    return f"{len(validated)} valid · {tail}"


def run_invoice_agent(text: str, currency: str, step_slot) -> list[dict]:
    """3-step invoice agent: Extract → Validate → Finalize."""
    results = run_steps(
        step_slot, "Invoice agent · live reasoning",
        [
            Step("Extract structured items from your description",
                 "Parsing services, quantities, and rates…",
                 lambda prev: parse_items_from_text(text, currency),
                 lambda r: f"Identified {len(r)} candidate item(s) from free text."),
            Step("Validate quantities, rates, and totals",
                 "Running deterministic checks (qty > 0, rate ≥ 0, no blanks)…",
                 lambda prev: _validate(prev[0]),
                 _validation_detail),
            Step("Assemble invoice-ready rows",
                 "Writing validated rows into the invoice form…",
                 lambda prev: prev[1][0],
                 lambda r: f"{len(r)} row(s) ready — review and click Preview Invoice."),
        ],
    )
    return results[2]
