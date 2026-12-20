
from fastapi import FastAPI, HTTPException

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.llm_service import (
    generate_response,
    MODEL_NAME
)

app = FastAPI(
    title="AI Knowledge Assistant",
    description="An AI-powered knowledge assistant using local LLMs",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "AI Knowledge Assistant API is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "model": MODEL_NAME
    }


@app.post("/api/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    try:
        answer = generate_response(request.question)

        return ChatResponse(
            question=request.question,
            answer=answer,
            model=MODEL_NAME
        )

    except Exception as error:
        raise HTTPException(
            status_code=503,
            detail=f"AI model error: {str(error)}"
        )
