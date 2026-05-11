import time
from core.ai import ask_ai
from core.components.agent_steps import render_agent_steps


PRIORITY_COLORS = {
    "P1": ("DC2626_1", "FEF2F2_1", "FCA5A5_1"),
    "P2": ("D97706_1", "FFFBEB_1", "FCD34D_1"),
    "P3": ("16A34A_1", "F0FDF4_1", "86EFAC_1"),
}


def run_support_agent(ticket: str, product: str, step_slot) -> dict:
    """3-step support agent: Classify → Plan response → Write reply."""
    steps = [
        {"title": "Classify ticket and assess urgency",
         "detail": "Detecting category, sentiment, and priority…", "status": "active"},
        {"title": "Plan the response strategy",
         "detail": "Waiting on Step 1…",                          "status": "pending"},
        {"title": "Write the support reply",
         "detail": "Waiting on Step 2…",                          "status": "pending"},
    ]
    with step_slot.container():
        render_agent_steps(steps, title="Support agent · live reasoning")

    t0 = time.perf_counter()
    classify_system = (
        "You are a support triage specialist. Read the ticket and reply with ONE line — no other text: "
        "CATEGORY=<bug|billing|feature-request|account|how-to|complaint|other>; "
        "PRIORITY=<P1|P2|P3>; "
        "SENTIMENT=<angry|frustrated|neutral|positive>; "
        "SUMMARY=<6-10 word description of the core issue>"
    )
    classification = ask_ai(
        f"Product: {product or 'not specified'}\nTicket: {ticket}",
        system=classify_system,
    ).strip().splitlines()[0][:220]
    steps[0].update(status="done", seconds=time.perf_counter() - t0, detail=classification or "Classified.")
    steps[1]["status"] = "active"
    steps[1]["detail"] = "Deciding tone, what to acknowledge, and what to promise…"
    with step_slot.container():
        render_agent_steps(steps, title="Support agent · live reasoning")

    t1 = time.perf_counter()
    plan_system = (
        "You are a customer success strategist. Given a ticket classification, produce a 2-bullet "
        "response plan (max 25 words total). Format: '• <what to acknowledge first> • <resolution path>'. "
        "Bullets only, no preamble."
    )
    plan = ask_ai(
        f"Classification: {classification}\nProduct: {product or 'not specified'}\nTicket: {ticket}",
        system=plan_system,
    ).strip()
    steps[1].update(status="done", seconds=time.perf_counter() - t1,
                    detail=plan.replace("\n", " · ")[:200] or "Strategy set.")
    steps[2]["status"] = "active"
    steps[2]["detail"] = "Writing a clear, empathetic support reply…"
    with step_slot.container():
        render_agent_steps(steps, title="Support agent · live reasoning")

    t2 = time.perf_counter()
    reply_system = (
        "You are a senior customer support specialist. Write a reply to the customer ticket. Rules:\n"
        "- Acknowledge the specific issue in the first sentence (not 'Thank you for contacting us')\n"
        "- Give a concrete next step or resolution — not vague promises\n"
        "- If it's a bug: acknowledge, give ETA if possible, offer workaround\n"
        "- If it's billing: be precise about amounts and timelines\n"
        "- If it's a feature request: thank genuinely, explain process, set expectations\n"
        "- Keep it under 120 words. No corporate filler. End with one clear action.\n"
        "- Output ONLY the reply — no subject line, no meta-commentary.\n"
        f"Follow this plan: {plan}"
    )
    reply = ask_ai(
        f"Product: {product or 'not specified'}\nTicket: {ticket}",
        system=reply_system,
    )
    steps[2].update(status="done", seconds=time.perf_counter() - t2, detail="Reply ready.")
    with step_slot.container():
        render_agent_steps(steps, title="Support agent · live reasoning")

    return {"classification": classification, "plan": plan, "reply": reply}