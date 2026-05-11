import streamlit as st
from openai import OpenAI


# Provider options shown in the sidebar toggle.
# Open-source Mistral is FIRST so it is the default — aligns with the AMD
# hackathon requirement to favour open-weights models that can run on
# AMD Instinct GPUs via ROCm. OpenAI is kept only as a fallback for users
# without a Hugging Face token.
PROVIDERS = ["Open-source  (Mistral 7B · AMD-ready)", "OpenAI  (GPT-4o Mini · fallback)"]


def ask_hf(prompt: str, system: str = "") -> str:
    """
    Send a prompt to Mistral-7B via an OpenAI-compatible endpoint.

    Priority order:
      1. AMD vLLM endpoint (if `AMD_VLLM_URL` is set in secrets) — production path
      2. Hugging Face Inference API (if `HF_API_KEY` is set)      — backup path

    Both speak the OpenAI wire format, so the same client code handles both.
    """
    amd_url = st.secrets.get("AMD_VLLM_URL", "").strip()
    hf_key  = st.secrets.get("HF_API_KEY", "").strip()

    if amd_url:
        # ── AMD MI300X / vLLM (ROCm) — preferred when configured ──
        base_url, api_key, source = amd_url.rstrip("/"), "not-needed", "AMD MI300X"
    elif hf_key and hf_key != "paste-your-key-here":
        # ── Hugging Face Inference API fallback ──
        base_url = "https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.2/v1"
        api_key, source = hf_key, "Hugging Face"
    else:
        st.error(
            "⚠️  No open-source endpoint configured. Add either "
            "`AMD_VLLM_URL` (production) or `HF_API_KEY` (fallback) to "
            "**.streamlit/secrets.toml** and restart."
        )
        st.stop()

    try:
        client = OpenAI(base_url=base_url, api_key=api_key)
        response = client.chat.completions.create(
            model="mistralai/Mistral-7B-Instruct-v0.2",
            max_tokens=1024,
            messages=[
                {"role": "system", "content": system or "You are a helpful business assistant."},
                {"role": "user",   "content": prompt},
            ],
        )
        # Stash provenance so the UI can prove "this came from AMD"
        st.session_state["last_inference_source"] = source
        return response.choices[0].message.content
    except Exception as e:
        err = str(e)
        if "429" in err or "quota" in err.lower():
            st.error(f"⚠️  {source} rate limit hit. Wait a moment and try again.")
        elif "401" in err or "403" in err or "unauthorized" in err.lower():
            st.error(f"⚠️  {source} auth failed. Check the credential in secrets.toml.")
        elif "Connection" in err or "connect" in err.lower() or "timeout" in err.lower():
            st.error(
                f"⚠️  Cannot reach {source} at `{base_url}`.\n\n"
                "If using AMD: check the SSH tunnel is still open "
                "(`ssh -L 8000:localhost:8000 root@<IP>` window must stay running) "
                "and that vLLM is still serving on the droplet."
            )
        else:
            st.error(f"⚠️  {source} error: {e}")
        st.stop()