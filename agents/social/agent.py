import json
import re
import time
from core.ai import ask_ai
from core.components.agent_steps import render_agent_steps


def run_social_agent(topic: str, goal: str, step_slot) -> dict:
    """3-step social media agent: Analyse → Draft 3 variants → Polish."""
    steps = [
        {"title": "Analyse topic and audience signals",
         "detail": "Identifying core message, tone, and platform fit…", "status": "active"},
        {"title": "Draft LinkedIn, X, and Newsletter variants",
         "detail": "Waiting on Step 1…",                               "status": "pending"},
        {"title": "Polish all three for publish-ready output",
         "detail": "Waiting on Step 2…",                               "status": "pending"},
    ]
    with step_slot.container():
        render_agent_steps(steps, title="Social media agent · live reasoning")

    t0 = time.perf_counter()
    analyse_system = (
        "You are a content strategist. Read the topic and reply with ONE line — no other text: "
        "CORE_MSG=<10-word max>; TONE=<professional|casual|inspirational|educational|promotional>; "
        "HOOK=<the single strongest angle to lead with, 8 words max>"
    )
    meta = ask_ai(f"Topic: {topic}\nGoal: {goal}", system=analyse_system).strip().splitlines()[0][:220]
    steps[0].update(status="done", seconds=time.perf_counter() - t0, detail=meta or "Topic analysed.")
    steps[1]["status"] = "active"
    steps[1]["detail"] = "Writing platform-specific drafts…"
    with step_slot.container():
        render_agent_steps(steps, title="Social media agent · live reasoning")

    t1 = time.perf_counter()
    draft_system = (
        "You are a social media copywriter. Output ONLY a valid JSON object — no prose, no code fences:\n"
        "{\"linkedin\": \"<draft>\", \"x\": \"<draft>\", \"newsletter\": \"<draft>\"}\n\n"
        "Platform rules:\n"
        "linkedin: 150-300 words, professional narrative tone, end with a question or CTA, use line breaks\n"
        "x: max 280 chars, punchy opener, 1-2 relevant hashtags, no fluff\n"
        "newsletter: 80-120 words, warm conversational tone, clear subject line first as 'Subject: ...', "
        "one specific CTA at the end"
    )
    raw = ask_ai(f"Topic: {topic}\nGoal: {goal}\nAnalysis: {meta}", system=draft_system).strip()
    match = re.search(r'\{[\s\S]*\}', raw)
    try:
        drafts = json.loads(match.group(0)) if match else {}
    except json.JSONDecodeError:
        drafts = {}
    steps[1].update(status="done", seconds=time.perf_counter() - t1,
                    detail="3 platform drafts ready — polishing now…")
    steps[2]["status"] = "active"
    steps[2]["detail"] = "Refining for clarity, hooks, and platform best practices…"
    with step_slot.container():
        render_agent_steps(steps, title="Social media agent · live reasoning")

    t2 = time.perf_counter()
    polish_system = (
        "You are a senior content editor. Polish each of these three social media drafts. "
        "Return ONLY valid JSON with the same three keys — no prose, no code fences:\n"
        "{\"linkedin\": \"<polished>\", \"x\": \"<polished>\", \"newsletter\": \"<polished>\"}\n\n"
        "Rules: remove filler words, sharpen the hook, ensure platform character/word limits are respected, "
        "keep the author's voice. Do not add generic phrases like 'Excited to share' or 'Thrilled to announce'."
    )
    raw2 = ask_ai(json.dumps(drafts), system=polish_system).strip()
    match2 = re.search(r'\{[\s\S]*\}', raw2)
    try:
        polished = json.loads(match2.group(0)) if match2 else drafts
    except json.JSONDecodeError:
        polished = drafts
    steps[2].update(status="done", seconds=time.perf_counter() - t2,
                    detail="All three posts ready.")
    with step_slot.container():
        render_agent_steps(steps, title="Social media agent · live reasoning")

    return {"meta": meta, "posts": polished}