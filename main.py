"""
Friday Update Service
----------------------
Turns a week's worth of task updates / commit messages into a short,
professional client-update email using an LLM (Groq or Gemini).

Endpoints:
  GET  /health          -> liveness check
  POST /friday-update    -> generate the client email
  GET  /                -> serves the frontend (static/index.html)
"""

import os
from pathlib import Path
from typing import List, Optional

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

load_dotenv()  # no-op in production if there's no .env file; used for local dev

# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------

LLM_PROVIDER = os.getenv("LLM_PROVIDER", "groq").lower()  # "groq" | "gemini"

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
# openai/gpt-oss-120b is Groq's current recommended general-purpose model
# (llama-3.3-70b-versatile was deprecated by Groq in June 2026). Check
# https://console.groq.com/docs/models if this ever stops working.
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
# Check https://ai.google.dev/gemini-api/docs/models for the current free-tier
# model list -- Google renames/retires these fairly often.
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
GEMINI_URL = (
    "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
)

app = FastAPI(title="Friday Update Service", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------------------------------
# Schemas
# ---------------------------------------------------------------------------


class FridayUpdateRequest(BaseModel):
    updates: List[str] = Field(
        ..., min_length=1, description="This week's task updates / commit messages"
    )
    project_name: Optional[str] = Field(default="the project")
    client_name: Optional[str] = Field(default=None)
    sender_name: Optional[str] = Field(default=None)


class FridayUpdateResponse(BaseModel):
    email: str
    provider: str
    model: str


# ---------------------------------------------------------------------------
# Prompt + LLM calls
# ---------------------------------------------------------------------------


def build_prompt(payload: FridayUpdateRequest) -> str:
    bullet_list = "\n".join(f"- {u}" for u in payload.updates)
    client = payload.client_name or "there"
    sender = payload.sender_name or "The Team"
    return (
        "You are writing a short, professional weekly status update email to a "
        f"client named {client} about \"{payload.project_name}\".\n\n"
        "Turn the raw task updates / commit messages below into a concise, "
        "friendly, professional email. Group related items, translate technical "
        "language into plain English a non-technical client can understand, and "
        f"keep the whole email under 200 words. Sign off as {sender}.\n\n"
        f"Raw updates this week:\n{bullet_list}\n\n"
        "Return ONLY the email text, including a subject line. Do not add any "
        "commentary before or after the email."
    )


async def call_groq(prompt: str) -> str:
    if not GROQ_API_KEY:
        raise HTTPException(
            status_code=500,
            detail="GROQ_API_KEY is not set on the server. Add it to your .env file.",
        )
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            GROQ_URL,
            headers={"Authorization": f"Bearer {GROQ_API_KEY}"},
            json={
                "model": GROQ_MODEL,
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.6,
            },
        )
    if resp.status_code != 200:
        raise HTTPException(status_code=502, detail=f"Groq API error: {resp.text}")
    data = resp.json()
    try:
        return data["choices"][0]["message"]["content"].strip()
    except (KeyError, IndexError) as exc:
        raise HTTPException(
            status_code=502, detail="Unexpected response shape from Groq."
        ) from exc


async def call_gemini(prompt: str) -> str:
    if not GEMINI_API_KEY:
        raise HTTPException(
            status_code=500,
            detail="GEMINI_API_KEY is not set on the server. Add it to your .env file.",
        )
    url = GEMINI_URL.format(model=GEMINI_MODEL)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            url,
            params={"key": GEMINI_API_KEY},
            json={"contents": [{"parts": [{"text": prompt}]}]},
        )
    if resp.status_code != 200:
        raise HTTPException(status_code=502, detail=f"Gemini API error: {resp.text}")
    data = resp.json()
    try:
        return data["candidates"][0]["content"]["parts"][0]["text"].strip()
    except (KeyError, IndexError) as exc:
        raise HTTPException(
            status_code=502, detail="Unexpected response shape from Gemini."
        ) from exc


async def generate_email(payload: FridayUpdateRequest) -> str:
    prompt = build_prompt(payload)
    if LLM_PROVIDER == "gemini":
        return await call_gemini(prompt)
    return await call_groq(prompt)


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------


@app.get("/health")
async def health():
    return {"status": "ok", "provider": LLM_PROVIDER}


@app.post("/friday-update", response_model=FridayUpdateResponse)
async def friday_update(payload: FridayUpdateRequest):
    email_text = await generate_email(payload)
    model = GEMINI_MODEL if LLM_PROVIDER == "gemini" else GROQ_MODEL
    return FridayUpdateResponse(email=email_text, provider=LLM_PROVIDER, model=model)


STATIC_DIR = Path(__file__).parent / "static"

# Serve the frontend. Must be mounted LAST so the routes above take priority.
app.mount("/", StaticFiles(directory=STATIC_DIR, html=True), name="static")
