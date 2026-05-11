import time
from core.ai import ask_ai
from core.components.agent_steps import render_agent_steps
from agents.email.prompt_builder import build_email_prompt


def run_email_agent(original_email: str, tone: str, your_name: str,
                    recipient_name: str, context: str, your_role: str,
                    step_slot) -> str:
    """3-step email agent. Updates `step_slot` so the user sees the trace live."""
    steps = [
        {"title": "Read & analyze the incoming email",
         "detail": "Detecting intent, tone signals, and urgency…",  "status": "active"},
        {"title": "Reason about the best response strategy",
         "detail": "Waiting on Step 1…",                            "status": "pending"},
        {"title": "Compose the polished reply",
         "detail": "Waiting on Step 2…",                            "status": "pending"},
    ]
    with step_slot.container():
        render_agent_steps(steps, title="Email agent · live reasoning")

    # ── Step 1 — Analyze ───────────────────────────────────────────────
    t0 = time.perf_counter()
    analyze_system = (
        "You are an email analyst. Read the email and reply with ONE short line "
        "in this exact format: TYPE=<request|complaint|inquiry|update|other>; "
        "URGENCY=<high|medium|low>; SUMMARY=<5-12 word summary>. No other text."
    )
    analysis = ask_ai(original_email, system=analyze_system).strip().splitlines()[0][:160]
    steps[0].update(status="done", seconds=time.perf_counter() - t0,
                    detail=analysis or "Signals captured.")
    steps[1]["status"] = "active"
    steps[1]["detail"] = f"Planning a {tone.lower()} response that addresses the analysis…"
    with step_slot.container():
        render_agent_steps(steps, title="Email agent · live reasoning")

    # ── Step 2 — Strategy ──────────────────────────────────────────────
    t1 = time.perf_counter()
    strat_system = (
        "You are an email strategist. Given an email analysis and a target tone, "
        "produce a 2-bullet plan (max 22 words total) describing the response "
        "approach. Bullets only, no preamble."
    )
    strat_prompt = (
        f"Analysis: {analysis}\nTarget tone: {tone}\n"
        f"User context: {context or '(none)'}\nWrite the 2-bullet plan."
    )
    strategy = ask_ai(strat_prompt, system=strat_system).strip()
    steps[1].update(status="done", seconds=time.perf_counter() - t1,
                    detail=strategy.replace("\n", " · ")[:200] or "Strategy set.")
    steps[2]["status"] = "active"
    steps[2]["detail"] = "Writing a clean, human reply that follows the strategy…"
    with step_slot.container():
        render_agent_steps(steps, title="Email agent · live reasoning")

    # ── Step 3 — Generate (uses existing rich prompt) ──────────────────
    t2 = time.perf_counter()
    prompt = build_email_prompt(
        original_email=original_email, tone=tone, your_name=your_name,
        recipient_name=recipient_name, context=context, your_role=your_role,
    )
    write_system = (
        "You are a senior professional email writer. "
        f"Follow this strategy: {strategy}. "
        "Write clear, human, polished emails. No AI filler. Output only the email."
    )
    reply = ask_ai(prompt, system=write_system)
    steps[2].update(status="done", seconds=time.perf_counter() - t2,
                    detail="Reply ready — review on the right.")
    with step_slot.container():
        render_agent_steps(steps, title="Email agent · live reasoning")
    return reply