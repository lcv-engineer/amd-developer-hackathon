import streamlit as st
from core.components.badges import render_model_badge


def dashboard_page():
    # Hero
    st.markdown(
        """
        <div class="hero">
            <div class="badge">AI-POWERED · FREE TO USE</div>
            <h1>OpsCopilot</h1>
            <p>
                Your AI copilot for daily operations.
                Automate invoices, emails, AP workflows, meeting notes, and more —
                powered by open-source Mistral 7B on AMD Instinct GPUs.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    render_model_badge()

    # Stats row
    st.markdown(
        """
        <div class="stat-row">
            <div class="stat">
                <div class="value">8</div>
                <div class="label">AI Tools</div>
            </div>
            <div class="stat">
                <div class="value">&lt; 5s</div>
                <div class="label">Avg. Response</div>
            </div>
            <div class="stat">
                <div class="value">4</div>
                <div class="label">Tone Options</div>
            </div>
            <div class="stat">
                <div class="value">∞</div>
                <div class="label">Iterations</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Feature cards
    st.markdown("<p class='section-title'>What can OpsCopilot do?</p>", unsafe_allow_html=True)
    st.markdown("<p class='section-sub'>Choose a tool below — or describe what you need to the assistant and let it route you there.</p>", unsafe_allow_html=True)

    r1c1, r1c2, r1c3, r1c4 = st.columns(4, gap="large")
    cards = [
        ("✉️", "Email Assistant",        "Reply to any email with the right tone — Formal, Friendly, Concise, or Empathetic. 3-step agent."),
        ("🧾", "Invoice Generator",      "Turn a plain-text description into a formatted, downloadable invoice in seconds."),
        ("📝", "Meeting Notes",          "Extract action items and format a clean summary from raw meeting notes or transcripts."),
        ("📄", "Contract Reviewer",      "Flag risky clauses, extract key terms, and get negotiation recommendations for any contract."),
        ("📣", "Social Media Writer",    "One topic → three platform-optimised posts: LinkedIn, X, and email newsletter."),
        ("💼", "Job Description",        "Describe a role in plain language — get a complete, publish-ready job description."),
        ("🎧", "Support Reply",          "Classify incoming tickets by priority and write clear, empathetic customer replies."),
        ("💰", "AP/AR Agent",            "Extract invoices, match POs, detect duplicates, and auto-route approvals — 4-step agent."),
    ]
    cols_row1 = [r1c1, r1c2, r1c3, r1c4]
    r2c1, r2c2, r2c3, r2c4 = st.columns(4, gap="large")
    cols_row2 = [r2c1, r2c2, r2c3, r2c4]
    all_cols = cols_row1 + cols_row2
    for col, (icon, title, desc) in zip(all_cols, cards):
        with col:
            st.markdown(
                f"""
                <div class="card">
                    <div class="icon">{icon}</div>
                    <h3>{title}</h3>
                    <p>{desc}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # How it works
    st.markdown("<hr class='divider'>", unsafe_allow_html=True)
    st.markdown("<p class='section-title'>How it works</p>", unsafe_allow_html=True)

    s1, s2, s3 = st.columns(3, gap="large")
    with s1:
        st.markdown("<div class='step-label'>Step 1</div>", unsafe_allow_html=True)
        st.markdown("**Choose a tool** from the sidebar navigation.")
    with s2:
        st.markdown("<div class='step-label'>Step 2</div>", unsafe_allow_html=True)
        st.markdown("**Fill in the form** — it takes less than a minute.")
    with s3:
        st.markdown("<div class='step-label'>Step 3</div>", unsafe_allow_html=True)
        st.markdown("**Copy or download** your AI-generated result.")