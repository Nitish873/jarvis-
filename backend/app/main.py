from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from jarvis_core.assistant import Assistant
from jarvis_core.config import load_settings


ROOT_DIR = Path(__file__).resolve().parents[2]
FRONTEND_DIR = ROOT_DIR / "frontend"

settings = load_settings()
assistant = Assistant.create(settings)

app = FastAPI(title="Jarvis API", version="0.1.0")
app.mount("/static", StaticFiles(directory=FRONTEND_DIR / "static"), name="static")


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    reply: str


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "online", "name": settings.name}


@app.get("/api/skills")
def skills() -> list[dict[str, str]]:
    return [
        {"name": skill.name, "description": skill.description}
        for skill in assistant.skills.skills
    ]


@app.post("/api/chat", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    return ChatResponse(reply=assistant.respond(request.message))


@app.get("/")
def index() -> FileResponse:
    return FileResponse(FRONTEND_DIR / "index.html")

