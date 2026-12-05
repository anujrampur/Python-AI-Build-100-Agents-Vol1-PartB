# Agent 48 — Streamlit Agent Dashboard

A simple UI dashboard for the demo agent from Agent 47.

## Setup
```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run dashboard.py
```

## Features
- Task dropdown (summarize / plan / explain)
- User input
- Run button
- Response and status display
- No network calls or LLM usage; deterministic demo agent

## Optional: Connect to Agent 47 API
Set `AGENT_API_URL` to `http://127.0.0.1:8000/agent` to use the FastAPI service instead of the local logic.
