import json
import re
import time
from core.ai import ask_ai
from core.components.agent_steps import render_agent_steps


def run_jd_agent(role: str, team: str, context: str, step_slot) -> dict:
    """3-step JD agent: Analyse role → Structure sections → Write full JD."""
    steps = [
        {"title": "Analyse the role and seniority level",
         "detail": "Mapping responsibilities, skills, and team fit…", "status": "active"},
        {"title": "Structure JD sections",
         "detail": "Waiting on Step 1…",                             "status": "pending"},
        {"title": "Write the complete job description",
         "detail": "Waiting on Step 2…",                             "status": "pending"},
    ]
    with step_slot.container():
        render_agent_steps(steps, title="JD agent · live reasoning")

    t0 = time.perf_counter()
    analyse_system = (
        "You are a talent strategist. Analyse the role and reply with ONE line — no other text: "
        "SENIORITY=<intern|junior|mid|senior|lead|director>; "
        "FUNCTION=<engineering|design|marketing|sales|ops|finance|product|other>; "
        "MUST_HAVE_SKILLS=<3-5 comma-separated core skills>"
    )
    meta = ask_ai(f"Role: {role}\nTeam: {team}\nContext: {context}", system=analyse_system).strip().splitlines()[0][:220]
    steps[0].update(status="done", seconds=time.perf_counter() - t0, detail=meta or "Role analysed.")
    steps[1]["status"] = "active"
    steps[1]["detail"] = "Outlining responsibilities, requirements, and nice-to-haves…"
    with step_slot.container():
        render_agent_steps(steps, title="JD agent · live reasoning")

    t1 = time.perf_counter()
    structure_system = (
        "You are a recruiting specialist. Output ONLY valid JSON — no prose, no code fences:\n"
        "{\"responsibilities\": [\"<bullet>\", ...], "
        "\"requirements\": [\"<bullet>\", ...], "
        "\"nice_to_have\": [\"<bullet>\", ...], "
        "\"perks_hint\": \"<2-3 word phrase describing ideal company pitch>\"}\n"
        "Aim for 5-7 responsibilities, 4-6 requirements, 3-4 nice-to-haves. Be specific, not generic."
    )
    raw = ask_ai(f"Role: {role}\nTeam: {team}\nContext: {context}\nAnalysis: {meta}",
                 system=structure_system).strip()
    match = re.search(r'\{[\s\S]*\}', raw)
    try:
        structure = json.loads(match.group(0)) if match else {}
    except json.JSONDecodeError:
        structure = {}
    steps[1].update(status="done", seconds=time.perf_counter() - t1,
                    detail=f"{len(structure.get('responsibilities', []))} responsibilities, "
                           f"{len(structure.get('requirements', []))} requirements drafted.")
    steps[2]["status"] = "active"
    steps[2]["detail"] = "Writing the full polished job description…"
    with step_slot.container():
        render_agent_steps(steps, title="JD agent · live reasoning")

    t2 = time.perf_counter()
    write_system = (
        "You are a senior talent acquisition writer. Write a complete, publish-ready job description "
        "using the role details and structured outline provided. Format with these sections:\n"
        "**About the Role** (2-3 sentences, exciting and specific)\n"
        "**What You'll Do** (bullet list from responsibilities)\n"
        "**What You Bring** (bullet list from requirements)\n"
        "**Bonus Points** (nice-to-haves)\n"
        "**Why Join Us** (2-3 sentences using the perks hint — make it genuine, not corporate filler)\n"
        "Use markdown. Do NOT use clichés like 'rockstar', 'ninja', 'fast-paced environment', "
        "'wear many hats', or 'self-starter'. Be direct and human."
    )
    jd_prompt = (f"Role: {role}\nTeam: {team}\nContext: {context}\n"
                 f"Analysis: {meta}\nStructure: {json.dumps(structure)}\n\nWrite the job description.")
    jd = ask_ai(jd_prompt, system=write_system)
    steps[2].update(status="done", seconds=time.perf_counter() - t2, detail="JD ready.")
    with step_slot.container():
        render_agent_steps(steps, title="JD agent · live reasoning")

    return {"meta": meta, "structure": structure, "jd": jd}