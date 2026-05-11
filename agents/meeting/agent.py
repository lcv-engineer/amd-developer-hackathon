import json
import re
import time
from core.ai import ask_ai
from core.components.agent_steps import render_agent_steps


def run_meeting_agent(raw_notes: str, step_slot) -> dict:
    """3-step meeting notes agent: Parse → Extract actions → Format summary."""
    steps = [
        {"title": "Parse the meeting transcript",
         "detail": "Identifying participants, topics, and key decisions…", "status": "active"},
        {"title": "Extract action items",
         "detail": "Waiting on Step 1…",                                   "status": "pending"},
        {"title": "Format shareable summary",
         "detail": "Waiting on Step 2…",                                   "status": "pending"},
    ]
    with step_slot.container():
        render_agent_steps(steps, title="Meeting agent · live reasoning")

    t0 = time.perf_counter()
    parse_system = (
        "You are a meeting analyst. Read the notes and reply with ONE line in this exact format — "
        "no other text: "
        "PARTICIPANTS=<comma-separated names or roles>; "
        "TOPICS=<2-4 word comma-separated list>; "
        "DECISIONS=<count of explicit decisions made>"
    )
    meta = ask_ai(raw_notes, system=parse_system).strip().splitlines()[0][:200]
    steps[0].update(status="done", seconds=time.perf_counter() - t0, detail=meta or "Parsed.")
    steps[1]["status"] = "active"
    steps[1]["detail"] = "Scanning for tasks, owners, and deadlines…"
    with step_slot.container():
        render_agent_steps(steps, title="Meeting agent · live reasoning")

    t1 = time.perf_counter()
    action_system = (
        "You are an action-item extractor. Output ONLY a valid JSON array — no prose, no code fences. "
        "Each element: {\"action\": \"<task>\", \"owner\": \"<name or role, or 'TBD'>\", \"deadline\": \"<date or 'TBD'>\"}. "
        "If no actions are mentioned, return []."
    )
    raw_actions = ask_ai(raw_notes, system=action_system).strip()
    match = re.search(r'\[[\s\S]*\]', raw_actions)
    try:
        actions = json.loads(match.group(0)) if match else []
        if not isinstance(actions, list):
            actions = []
    except json.JSONDecodeError:
        actions = []
    steps[1].update(
        status="done", seconds=time.perf_counter() - t1,
        detail=f"{len(actions)} action item(s) identified.",
    )
    steps[2]["status"] = "active"
    steps[2]["detail"] = "Writing clean, shareable summary…"
    with step_slot.container():
        render_agent_steps(steps, title="Meeting agent · live reasoning")

    t2 = time.perf_counter()
    summary_system = (
        "You are a professional meeting scribe. Given raw notes and extracted action items, "
        "write a clean meeting summary with three clearly labeled sections:\n"
        "1. **Key Discussion Points** — 3-5 bullets, one idea each\n"
        "2. **Decisions Made** — bullets for every concrete decision\n"
        "3. **Next Steps** — restate the action items in a table: | Action | Owner | Deadline |\n"
        "Use markdown. Be concise. No preamble or closing remarks."
    )
    action_block = json.dumps(actions, indent=2) if actions else "(none extracted)"
    summary_prompt = f"Raw notes:\n{raw_notes}\n\nExtracted actions:\n{action_block}\n\nWrite the meeting summary."
    summary = ask_ai(summary_prompt, system=summary_system)
    steps[2].update(status="done", seconds=time.perf_counter() - t2,
                    detail="Summary ready — review on the right.")
    with step_slot.container():
        render_agent_steps(steps, title="Meeting agent · live reasoning")

    return {"meta": meta, "actions": actions, "summary": summary}