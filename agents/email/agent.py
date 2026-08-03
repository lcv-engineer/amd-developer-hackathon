from core.ai import ask_ai
from core.agent_runner import Step, run_steps
from core.parsing import first_line
from agents.email.prompt_builder import build_email_prompt


ANALYZE_SYSTEM = (
    "You are an email analyst. Read the email and reply with ONE short line "
    "in this exact format: TYPE=<request|complaint|inquiry|update|other>; "
    "URGENCY=<high|medium|low>; SUMMARY=<5-12 word summary>. No other text."
)

STRATEGY_SYSTEM = (
    "You are an email strategist. Given an email analysis and a target tone, "
    "produce a 2-bullet plan (max 22 words total) describing the response "
    "approach. Bullets only, no preamble."
)


def run_email_agent(original_email: str, tone: str, your_name: str,
                    recipient_name: str, context: str, your_role: str,
                    step_slot) -> str:
    """3-step email agent. Updates `step_slot` so the user sees the trace live."""

    def analyze(prev):
        return first_line(ask_ai(original_email, system=ANALYZE_SYSTEM), 160)

    def strategize(prev):
        prompt = (
            f"Analysis: {prev[0]}\nTarget tone: {tone}\n"
            f"User context: {context or '(none)'}\nWrite the 2-bullet plan."
        )
        return ask_ai(prompt, system=STRATEGY_SYSTEM).strip()

    def compose(prev):
        write_system = (
            "You are a senior professional email writer. "
            f"Follow this strategy: {prev[1]}. "
            "Write clear, human, polished emails. No AI filler. Output only the email."
        )
        prompt = build_email_prompt(
            original_email=original_email, tone=tone, your_name=your_name,
            recipient_name=recipient_name, context=context, your_role=your_role,
        )
        return ask_ai(prompt, system=write_system)

    analysis, strategy, reply = run_steps(
        step_slot, "Email agent · live reasoning",
        [
            Step("Read & analyze the incoming email",
                 "Detecting intent, tone signals, and urgency…",
                 analyze, lambda r: r or "Signals captured."),
            Step("Reason about the best response strategy",
                 f"Planning a {tone.lower()} response that addresses the analysis…",
                 strategize, lambda r: r.replace("\n", " · ")[:200] or "Strategy set."),
            Step("Compose the polished reply",
                 "Writing a clean, human reply that follows the strategy…",
                 compose, lambda r: "Reply ready — review on the right."),
        ],
    )
    return reply
