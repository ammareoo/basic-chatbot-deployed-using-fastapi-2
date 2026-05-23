"""
FastAPI Backend — Stateless, Vercel-compatible
Also serves index.html for local development (python api/index.py)
"""

import os
from typing import List
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from groq import Groq

try:
    from dotenv import load_dotenv
    load_dotenv()
    load_dotenv("../.env")   # also check parent dir when running from api/
except ImportError:
    pass

app = FastAPI(title="Chatbot API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SYSTEM_PROMPT = (
    "You are a helpful, friendly, and knowledgeable AI assistant. "
    "You provide clear, concise, and accurate responses. "
    "You are conversational and warm. "
    "If you are unsure about something, say so honestly."
)

GROQ_MODEL = os.environ.get("GROQ_MODEL", "llama-3.3-70b-versatile")


# ── Schemas ────────────────────────────────────────────────────────────────────

class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=4000)
    history: List[Message] = Field(default=[])


class ChatResponse(BaseModel):
    reply: str


# ── Routes ─────────────────────────────────────────────────────────────────────

@app.get("/health")
def health():
    return {"status": "healthy", "model": GROQ_MODEL}


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        raise HTTPException(
            status_code=500,
            detail="GROQ_API_KEY not set. Get a free key at https://console.groq.com/keys",
        )

    try:
        client = Groq(api_key=api_key)

        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        for msg in req.history[-20:]:
            messages.append({"role": msg.role, "content": msg.content})
        messages.append({"role": "user", "content": req.message.strip()})

        completion = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=messages,
            max_tokens=1024,
        )

        reply = completion.choices[0].message.content
        if not reply:
            raise ValueError("Empty response from Groq.")

        return ChatResponse(reply=reply)

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Groq API error: {str(e)}")


@app.get("/")
def serve_frontend():
    """Serve the HTML frontend for local development."""
    for path in ["index.html", "../index.html"]:
        if os.path.exists(path):
            return FileResponse(path, media_type="text/html")
    return {"status": "ok", "message": "API is running. index.html not found."}


# ── Local dev entrypoint ───────────────────────────────────────────────────────

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", "8000"))
    print(f"\nStarting chatbot at http://localhost:{port}")
    print(f"   Open http://localhost:{port} in your browser\n")
    uvicorn.run("index:app", host="0.0.0.0", port=port, reload=False)
