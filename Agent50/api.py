from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator
from assistant_core import handle_request


app = FastAPI(title="Agent 50 Personal Super Assistant API", version="1.0.0")


class RequestModel(BaseModel):
    request: str = Field(min_length=1, max_length=2000)

    @field_validator("request")
    @classmethod
    def reject_whitespace_only(cls, value):
        if not value.strip():
            raise ValueError("Request cannot be blank.")
        return value



@app.get("/")
def home():
    return {"name": "Agent 50", "status": "running"}



@app.post("/assistant")
def assistant(payload: RequestModel):
    return handle_request(payload.request)
