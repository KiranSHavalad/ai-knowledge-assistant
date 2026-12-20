
from fastapi import FastAPI, HTTPException, UploadFile, File

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.llm_service import (
    generate_response,
    MODEL_NAME
)
from app.schemas.document import DocumentUploadResponse
from app.services.document_service import process_pdf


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
        


@app.post(
    "/api/documents/upload",
    response_model=DocumentUploadResponse
)
async def upload_document(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported"
        )

    try:
        file_content = await file.read()

        if not file_content:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty"
            )

        if len(file_content) > 10 * 1024 * 1024:
            raise HTTPException(
                status_code=413,
                detail="PDF size must not exceed 10 MB"
            )

        result = process_pdf(file_content)

        if not result["chunks"]:
            raise HTTPException(
                status_code=422,
                detail="No extractable text found in this PDF"
            )

        return DocumentUploadResponse(
            filename=file.filename,
            total_pages=result["total_pages"],
            extracted_characters=result["extracted_characters"],
            total_chunks=len(result["chunks"]),
            preview_chunks=result["chunks"][:3]
        )

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Unable to process PDF. Please check the file."
        )

    finally:
        await file.close()
