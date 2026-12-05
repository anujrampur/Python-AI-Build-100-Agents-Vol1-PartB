from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from agent import process_task



app = FastAPI(
    title="Agent 47 — FastAPI Agent API",
    description="A beginner-friendly HTTP API wrapper for a deterministic Python agent.",
    version="1.0.0",
)


class AgentRequest(BaseModel):
    message: str = Field(min_length=1, max_length=2000, description="User message")
    task: str = Field(min_length=1, description="summarize, plan, or explain")


class AgentResponse(BaseModel):
    task: str
    reply: str
    status: str



@app.get("/")
def root():
    return {"name": "Agent 47 API", "status": "running", "docs": "/docs"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/agent", response_model=AgentResponse)
def run_agent(request: AgentRequest):
    normalized_message = request.message.strip()
    normalized_task = request.task.strip().lower()
    if not normalized_message:
        raise HTTPException(status_code=400, detail="Message cannot be empty.")
    try:
        reply = process_task(normalized_message, normalized_task)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    return AgentResponse(task=normalized_task, reply=reply, status="completed")
