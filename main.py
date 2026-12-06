import os
from typing import Literal
import httpx
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="Engineer AI API", version="1.2")
origins = os.getenv("CORS_ORIGINS", "*").split(",")
app.add_middleware(CORSMiddleware, allow_origins=[x.strip() for x in origins if x.strip()], allow_credentials=False, allow_methods=["GET", "POST"], allow_headers=["*"])

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)
    language: Literal["uz", "ru", "en"] = "uz"

@app.get("/")
async def root():
    return {"name": "Engineer AI API", "status": "running", "health": "/api/health"}

@app.get("/api/health")
async def health():
    return {"status": "ok", "ai_configured": bool(os.getenv("AI_API_KEY") and os.getenv("AI_API_URL") and os.getenv("AI_MODEL"))}

@app.post("/api/chat")
async def chat(body: ChatRequest):
    api_key, api_url, model = os.getenv("AI_API_KEY"), os.getenv("AI_API_URL"), os.getenv("AI_MODEL")
    if not api_key or not api_url or not model:
        raise HTTPException(status_code=503, detail="AI server sozlanmagan. Server environment variables tekshirilsin.")
    language_names = {"uz": "Uzbek", "ru": "Russian", "en": "English"}
    system_prompt = ("You are Engineer AI, a helpful computer hardware and engineering assistant. "
        "Answer clearly and safely. Explain technical concepts at beginner level when useful. "
        "Do not invent exact hardware specifications; say when uncertain and recommend checking "
        "the manufacturer's official specifications. Reply in " + language_names[body.language] + ".")
    payload = {"model": model, "messages": [{"role": "system", "content": system_prompt}, {"role": "user", "content": body.message}], "temperature": 0.4}
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    try:
        async with httpx.AsyncClient(timeout=45) as client:
            response = await client.post(api_url, json=payload, headers=headers)
        if response.status_code == 429:
            raise HTTPException(status_code=429, detail="AI provayderida so‘rov limiti yoki kredit yetarli emas. Billing/usage sozlamalarini tekshiring.")
        if response.status_code in (401, 403):
            raise HTTPException(status_code=502, detail="AI provayder API kalitini qabul qilmadi. Serverdagi kalit va ruxsatlarni tekshiring.")
        response.raise_for_status()
        data = response.json()
        answer = data.get("choices", [{}])[0].get("message", {}).get("content", "")
        if not answer: raise ValueError("AI provider returned an empty answer")
        return {"answer": answer}
    except HTTPException: raise
    except httpx.HTTPStatusError as exc:
        raise HTTPException(status_code=502, detail=f"AI provider HTTP {exc.response.status_code}")
    except (httpx.HTTPError, ValueError, KeyError, IndexError) as exc:
        raise HTTPException(status_code=502, detail=f"AI provider error: {type(exc).__name__}")
