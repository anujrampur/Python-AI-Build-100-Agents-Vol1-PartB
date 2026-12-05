# Agent 47 — FastAPI Agent API

Turn a simple Python agent into an HTTP API using FastAPI.

## Requirements
Python 3.10+

## Setup
```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS/Linux
source .venv/bin/activate
pip install -r requirements.txt
```

## Start the API
```bash
uvicorn app:app --reload
```
Open http://127.0.0.1:8000/docs for the interactive Swagger UI.

## Example request
POST `/agent`
```json
{
  "message": "Hello agent",
  "task": "summarize"
}
```
Example response:
```json
{
  "task": "summarize",
  "reply": "Summary request received: Hello agent",
  "status": "completed"
}
```

This is a deterministic demo agent, not an LLM. The API currently supports `summarize`, `plan`, and `explain`. It returns a safe placeholder response and does not call external services.

## Run tests

From the project folder:

```bash
python -m unittest discover -v
```

The test suite checks the deterministic agent logic and the HTTP endpoints. The API test client dependency (`httpx`) is included in `requirements.txt`.
