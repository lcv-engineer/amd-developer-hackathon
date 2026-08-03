CSS_CHAT = """
        /* ── Assistant page ── */

        /* Chat thread */
        .chat-thread { display: flex; flex-direction: column; gap: 18px; margin: 24px 0 8px 0; }

        /* User message — right-aligned blue bubble */
        .user-bubble { display: flex; justify-content: flex-end; }
        .user-bubble-inner {
            background: #1D4ED8;
            color: white;
            padding: 12px 18px;
            border-radius: 18px 18px 4px 18px;
            max-width: 80%;
            font-size: 0.92rem;
            line-height: 1.55;
            white-space: pre-wrap;
            word-break: break-word;
        }

        /* BizAI message — left-aligned with avatar */
        .bizai-row { display: flex; gap: 10px; align-items: flex-start; }
        .bizai-avatar {
            width: 34px; height: 34px; min-width: 34px;
            background: linear-gradient(135deg, #1D4ED8, #0F172A);
            border-radius: 50%;
            display: flex; align-items: center; justify-content: center;
            font-size: 0.85rem; color: white; font-weight: 700;
        }
        .bizai-bubble {
            background: white;
            border: 1px solid #E2E8F0;
            padding: 14px 18px;
            border-radius: 4px 18px 18px 18px;
            max-width: 80%;
            font-size: 0.92rem;
            color: #1E293B;
            line-height: 1.65;
            box-shadow: 0 1px 4px rgba(0,0,0,0.05);
        }

        /* Routing confirmation card inside the BizAI bubble */
        .routing-confirm {
            background: #F0FDF4;
            border: 1px solid #86EFAC;
            border-radius: 10px;
            padding: 14px 18px;
            margin-top: 4px;
        }
        .routing-confirm .rc-tag {
            font-size: 0.68rem; font-weight: 700; color: #16A34A;
            text-transform: uppercase; letter-spacing: 0.09em; margin-bottom: 5px;
        }
        .routing-confirm .rc-title { font-size: 0.97rem; font-weight: 600; color: #0F172A; }
        .routing-confirm .rc-sub   { font-size: 0.85rem; color: #475569; margin-top: 3px; line-height: 1.5; }

        /* Clarification / low-confidence card */
        .clarify-card {
            background: #FFFBEB;
            border: 1px solid #FCD34D;
            border-radius: 10px;
            padding: 14px 18px;
            margin-top: 4px;
            font-size: 0.9rem;
            color: #78350F;
            line-height: 1.55;
        }

        /* Chip buttons */
        .chip-row { display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 16px; }

        /* From-assistant banner on email/invoice pages */
        .assistant-banner {
            background: #EFF6FF;
            border: 1px solid #BFDBFE;
            border-left: 4px solid #1D4ED8;
            border-radius: 8px;
            padding: 10px 16px;
            font-size: 0.85rem;
            color: #1E40AF;
            margin-bottom: 20px;
        }
"""