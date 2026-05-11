CSS_CONTROLS = """
        /* ── Badge ── */
        .badge {
            display: inline-block;
            background: DBEAFE_1;
            color: 1D4ED8_1;
            font-size: 0.75rem;
            font-weight: 600;
            padding: 3px 10px;
            border-radius: 20px;
            margin-bottom: 16px;
            letter-spacing: 0.04em;
        }

        /* ── Primary button override ── */
        .stButton > button {
            background: 1D4ED8_1;
            color: white;
            border: none;
            border-radius: 8px;
            padding: 10px 24px;
            font-weight: 600;
            font-size: 0.95rem;
            transition: background 0.2s;
        }
        .stButton > button:hover { background: 1E40AF_1; color: white; }
        .stButton > button:disabled { background: 94A3B8_1; }

        /* ── Form inputs ── */
        .stTextInput > div > div > input,
        .stTextArea > div > div > textarea,
        .stSelectbox > div > div {
            border-radius: 8px;
            border-color: E2E8F0_1;
        }

        /* ── Step labels ── */
        .step-label {
            font-size: 0.75rem;
            font-weight: 600;
            color: 1D4ED8_1;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            margin-bottom: 4px;
        }
"""