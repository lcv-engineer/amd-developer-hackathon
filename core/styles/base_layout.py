CSS_LAYOUT = """
        /* ── Base ── */
        html, body, [class*="css"] {
            font-family: 'Inter', 'Segoe UI', sans-serif;
        }

        /* ── Hide Streamlit chrome ── */
        #MainMenu, footer, header { visibility: hidden; }

        /* ── Sidebar ── */
        [data-testid="stSidebar"] {
            background: 0F172A_1;
            border-right: 1px solid 1E293B_1;
        }
        [data-testid="stSidebar"] * {
            color: CBD5E1_1 !important;
        }
        [data-testid="stSidebar"] .stRadio label {
            font-size: 0.95rem;
            padding: 6px 0;
            cursor: pointer;
        }

        /* ── Hero banner ── */
        .hero {
            background: linear-gradient(135deg, 1E3A5F_1 0%, 0F172A_1 100%);
            border-radius: 16px;
            padding: 48px 40px;
            margin-bottom: 32px;
            color: white;
        }
        .hero h1 {
            font-size: 2.4rem;
            font-weight: 700;
            margin: 0 0 12px 0;
            letter-spacing: -0.5px;
        }
        .hero p {
            font-size: 1.1rem;
            color: 94A3B8_1;
            margin: 0;
            max-width: 600px;
            line-height: 1.6;
        }

        /* ── Feature cards ── */
        .card {
            background: FFFFFF_1;
            border: 1px solid E2E8F0_1;
            border-radius: 12px;
            padding: 28px 24px;
            height: 100%;
            transition: box-shadow 0.2s;
        }
        .card:hover { box-shadow: 0 4px 20px rgba(0,0,0,0.08); }
        .card .icon { font-size: 2rem; margin-bottom: 12px; }
        .card h3 { font-size: 1.1rem; font-weight: 600; margin: 0 0 8px 0; color: 0F172A_1; }
        .card p  { font-size: 0.9rem; color: 64748B_1; margin: 0; line-height: 1.5; }

        /* ── Stat tiles ── */
        .stat-row { display: flex; gap: 16px; margin-bottom: 32px; flex-wrap: wrap; }
        .stat {
            flex: 1;
            min-width: 140px;
            background: F8FAFC_1;
            border: 1px solid E2E8F0_1;
            border-radius: 10px;
            padding: 20px;
            text-align: center;
        }
        .stat .value { font-size: 1.8rem; font-weight: 700; color: 0F172A_1; }
        .stat .label { font-size: 0.8rem; color: 64748B_1; margin-top: 4px; text-transform: uppercase; letter-spacing: 0.05em; }

        /* ── Section headings ── */
        .section-title {
            font-size: 1.5rem;
            font-weight: 700;
            color: 0F172A_1;
            margin: 0 0 4px 0;
        }
        .section-sub {
            font-size: 0.95rem;
            color: 64748B_1;
            margin: 0 0 28px 0;
        }

        /* ── Divider ── */
        .divider { border: none; border-top: 1px solid E2E8F0_1; margin: 24px 0; }

        /* ── Output box ── */
        .output-box { background:#f8fafc; border:1px solid E2E8F0_1; border-radius:10px; padding:20px; font-family:monospace; font-size:0.88rem; color:#1e293b; white-space:pre-wrap; line-height:1.7; }
"""