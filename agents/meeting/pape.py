import streamlit as st
from agents.meeting.agent import run_meeting_agent
from core.components.badges import render_model_badge, render_stack_ribbon


def meeting_page():
    st.markdown("<p class='section-title'>📝 Meeting Notes</p>", unsafe_allow_html=True)
    render_model_badge()
    render_stack_ribbon()
    st.markdown(
        "<p class='section-sub'>"
        "Paste raw notes or a transcript — a 3-step agent parses the discussion, "
        "extracts action items, and formats a clean summary ready to share."
        "</p>",
        unsafe_allow_html=True,
    )
    st.markdown("<hr class='divider'>", unsafe_allow_html=True)

    demo_col, _ = st.columns([1, 4])
    with demo_col:
        if st.button("📥  Load demo notes", help="Pre-fill a realistic meeting transcript.", use_container_width=True, key="mn_demo"):
            st.session_state["mn_notes"] = (
                "Product sync — May 8 2026\n"
                "Attendees: Sarah (PM), Dev (eng lead), Aiko (design), Marcus (marketing)\n\n"
                "Sarah: Sprint 14 retro — deployment pipeline broke twice. Dev says it's fixed now, "
                "needs a staging smoke-test before next release.\n"
                "Aiko: New onboarding screens are done but need copy review. Sarah will send final "
                "copy by EOD Friday.\n"
                "Marcus: Blog post about the v2 launch needs to go out next Tuesday. Needs product "
                "screenshots from Aiko by Monday.\n"
                "Dev: API rate-limit bug is still open — low priority but affects enterprise tier. "
                "Dev to patch by end of next week.\n"
                "Agreed: next sprint starts Monday. Sprint goal: ship the onboarding flow to 10% of users."
            )
            st.rerun()

    left, right = st.columns([1, 1], gap="large")

    with left:
        notes_input = st.text_area(
            label="Meeting notes",
            placeholder=(
                "Paste raw notes, bullet points, or a transcript.\n\n"
                "Works with any format — no cleanup needed before pasting."
            ),
            height=320,
            label_visibility="collapsed",
            key="mn_notes",
        )
        run_btn = st.button(
            "📝 Generate Summary",
            disabled=not (notes_input or "").strip(),
            use_container_width=True,
        )

    with right:
        st.markdown("**AI-Generated Summary**")

        if run_btn and (notes_input or "").strip():
            st.session_state.pop("mn_result", None)
            step_slot = st.empty()
            with st.spinner("Agent working — parsing, extracting, then formatting…"):
                result = run_meeting_agent(notes_input.strip(), step_slot)
            st.session_state["mn_result"] = result

        if "mn_result" in st.session_state:
            result = st.session_state["mn_result"]
            summary = result.get("summary", "")
            actions = result.get("actions", [])

            if actions:
                st.markdown(
                    f"<div style='background:#f0fdf4; border:1px solid 86EFAC_1; border-radius:9px; "
                    f"padding:10px 16px; margin-bottom:12px; font-size:0.83rem; color:#15803d; font-weight:600;'>"
                    f"✓ {len(actions)} action item(s) extracted</div>",
                    unsafe_allow_html=True,
                )

            st.markdown(summary)

            full_text = f"Meeting Summary\n{'='*40}\n\n{summary}"
            st.download_button(
                label="⬇️ Download .txt",
                data=full_text,
                file_name="meeting_summary.txt",
                mime="text/plain",
                use_container_width=True,
            )
        else:
            st.markdown(
                """
                <div style="height:340px; background:#f8fafc; border:1px dashed CBD5E1_1;
                            border-radius:10px; display:flex; align-items:center;
                            justify-content:center; color:#94a3b8; font-size:0.9rem;">
                    Your meeting summary will appear here
                </div>
                """,
                unsafe_allow_html=True,
            )