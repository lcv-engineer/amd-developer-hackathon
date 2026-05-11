# OpsCopilot — AI Agent for Daily Business Operations

A Streamlit app that automates the repetitive daily tasks that drain hours from real workers — AP clerks, coordinators, managers — so they can focus on decisions that actually matter.

Built for the **AMD AI Hackathon — Track 1: AI Agents & Agentic Workflows**.
Inference runs on **open-source Mistral 7B served via vLLM on AMD Instinct MI300X over ROCm**.

---

## What it does

Each tool is a **multi-step agent** — not a single LLM call. Every step is rendered live in the UI so you see the reasoning, not just the result.

| Tool                       | Steps                                                          | Who it helps                            |
| -------------------------- | -------------------------------------------------------------- | --------------------------------------- |
| **💰 AP/AR Agent**         | Extract invoice → Match PO → Detect duplicate → Route approval | AP/AR clerk (~12 min/invoice → seconds) |
| **✉️ Email Assistant**     | Analyze → Strategize → Compose                                 | Anyone writing professional emails      |
| **🧾 Invoice Generator**   | Extract line items → Validate → Assemble                       | Freelancers, finance teams              |
| **📝 Meeting Notes**       | Parse transcript → Extract action items → Format summary       | Team leads, EAs                         |
| **📄 Contract Reviewer**   | Extract structure → Flag risks → Write memo                    | Legal, ops, procurement                 |
| **📣 Social Media Writer** | Research → Plan → Write (LinkedIn + X + newsletter)            | Marketing                               |
| **💼 Job Description**     | Extract requirements → Structure → Write JD                    | HR, hiring managers                     |
| **🎧 Support Reply**       | Classify ticket → Plan response → Write reply                  | Customer support                        |

---

## Architecture

![High-level architecture](docs/architecture.png)

- **Model:** `mistralai/Mistral-7B-Instruct-v0.2` — open-source, no vendor lock-in
- **Serving:** vLLM 0.6+ on the official `rocm/vllm` Docker image
- **Hardware:** Single AMD Instinct MI300X (AMD Developer Cloud)
- **Wire format:** OpenAI-compatible — zero code change to swap providers

---

## Run locally

### Prerequisites

```bash
pip install -r requirements.txt
```

### Option A — AMD MI300X endpoint (production)

1. Start vLLM on your AMD instance:
   ```bash
   docker exec -d rocm bash -c "vllm serve mistralai/Mistral-7B-Instruct-v0.2 --host 0.0.0.0 --port 8000 > /var/log/vllm.log 2>&1"
   ```
2. Open an SSH tunnel from your laptop:
   ```bash
   ssh -L 8000:localhost:8000 root@<DROPLET_IP>
   ```
3. Create `.streamlit/secrets.toml`:
   ```toml
   AMD_VLLM_URL = "http://localhost:8000/v1"
   ```

### Option B — Hugging Face Inference API (quick demo, no GPU needed)

Create `.streamlit/secrets.toml`:

```toml
HF_API_KEY = "hf_..."
```

### Option C — OpenAI fallback

```toml
OPENAI_API_KEY = "sk-..."
```

### Start the app

```bash
streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser.
Select the AI provider in the sidebar — **Open-source (Mistral 7B)** is the default.

---

## Project layout

```
AMD-Hackathon/
├── app.py              # All agent logic and UI (single file)
├── requirements.txt
├── SETUP_GUIDE.md      # Step-by-step setup walkthrough
├── docs/
│   ├── benchmark.txt   # Throughput numbers + reproduction script
│   ├── rocm-smi-idle.png
│   └── rocm-smi-under-load.png
└── README.md
```

---

## Performance (single MI300X)

| Metric                     | Value           |
| -------------------------- | --------------- |
| Throughput (steady-state)  | ~223 tok/s      |
| GPU utilization under load | 64%             |
| Power draw                 | 560W (cap 750W) |
| VRAM used                  | ~14 GB          |

---

## License

MIT
