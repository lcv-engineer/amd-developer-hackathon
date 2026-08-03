from core.ai import ask_ai
from core.agent_runner import Step, run_steps
from core.parsing import first_line


PRIORITY_COLORS = {
    "P1": ("#DC2626", "#FEF2F2", "#FCA5A5"),
    "P2": ("#D97706", "#FFFBEB", "#FCD34D"),
    "P3": ("#16A34A", "#F0FDF4", "#86EFAC"),
}

CLASSIFY_SYSTEM = (
    "You are a support triage specialist. Read the ticket and reply with ONE line — no other text: "
    "CATEGORY=<bug|billing|feature-request|account|how-to|complaint|other>; "
    "PRIORITY=<P1|P2|P3>; "
    "SENTIMENT=<angry|frustrated|neutral|positive>; "
    "SUMMARY=<6-10 word description of the core issue>"
)

PLAN_SYSTEM = (
    "You are a customer success strategist. Given a ticket classification, produce a 2-bullet "
    "response plan (max 25 words total). Format: '• <what to acknowledge first> • <resolution path>'. "
    "Bullets only, no preamble."
)


def run_support_agent(ticket: str, product: str, step_slot) -> dict:
    """3-step support agent: Classify → Plan response → Write reply."""
    product_line = f"Product: {product or 'not specified'}"

    def classify(prev):
        return first_line(
            ask_ai(f"{product_line}\nTicket: {ticket}", system=CLASSIFY_SYSTEM), 220
        )

    def plan(prev):
        return ask_ai(
            f"Classification: {prev[0]}\n{product_line}\nTicket: {ticket}",
            system=PLAN_SYSTEM,
        ).strip()

    def write(prev):
        reply_system = (
            "You are a senior customer support specialist. Write a reply to the customer ticket. Rules:\n"
            "- Acknowledge the specific issue in the first sentence (not 'Thank you for contacting us')\n"
            "- Give a concrete next step or resolution — not vague promises\n"
            "- If it's a bug: acknowledge, give ETA if possible, offer workaround\n"
            "- If it's billing: be precise about amounts and timelines\n"
            "- If it's a feature request: thank genuinely, explain process, set expectations\n"
            "- Keep it under 120 words. No corporate filler. End with one clear action.\n"
            "- Output ONLY the reply — no subject line, no meta-commentary.\n"
            f"Follow this plan: {prev[1]}"
        )
        return ask_ai(f"{product_line}\nTicket: {ticket}", system=reply_system)

    classification, response_plan, reply = run_steps(
        step_slot, "Support agent · live reasoning",
        [
            Step("Classify ticket and assess urgency",
                 "Detecting category, sentiment, and priority…",
                 classify, lambda r: r or "Classified."),
            Step("Plan the response strategy",
                 "Deciding tone, what to acknowledge, and what to promise…",
                 plan, lambda r: r.replace("\n", " · ")[:200] or "Strategy set."),
            Step("Write the support reply",
                 "Writing a clear, empathetic support reply…",
                 write, lambda r: "Reply ready."),
        ],
    )
    return {"classification": classification, "plan": response_plan, "reply": reply}
