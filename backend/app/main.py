
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.llm_service import (
    generate_response,
    MODEL_NAME
)
from app.schemas.document import DocumentUploadResponse
from app.services.document_service import process_pdf
from app.services.embedding_service import generate_embeddings

from app.services.vector_store import (
    store_chunks,
    get_collection_count
)
from app.schemas.chat import RAGChatResponse
from app.services.rag_service import generate_rag_response


app = FastAPI(
    title="AI Knowledge Assistant",
    description="An AI-powered knowledge assistant using local LLMs",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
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

        # Step 1: Extract and chunk PDF
        result = process_pdf(file_content)

        chunks = result["chunks"]

        if not chunks:
            raise HTTPException(
                status_code=422,
                detail="No extractable text found in this PDF"
            )

        # Step 2: Generate embeddings
        texts = [
            chunk["text"] for chunk in chunks
        ]

        embeddings = generate_embeddings(texts)

        # Step 3: Store in ChromaDB
        storage_result = store_chunks(
            filename=file.filename,
            chunks=chunks,
            embeddings=embeddings
        )

        return DocumentUploadResponse(
            filename=file.filename,
            total_pages=result["total_pages"],
            extracted_characters=result["extracted_characters"],
            total_chunks=len(chunks),
            preview_chunks=chunks[:3],
            document_id=storage_result["document_id"],
            stored_chunks=storage_result["stored_chunks"]
        )

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Document processing or vector storage failed"
        )

    finally:
        await file.close()


@app.get("/api/documents/stats")
def document_stats():

    return {
        "collection": "knowledge_documents",
        "total_chunks": get_collection_count()
    }


@app.post(
    "/api/rag/chat",
    response_model=RAGChatResponse
)
def rag_chat(request: ChatRequest):

    try:
        result = generate_rag_response(request.question)

        return RAGChatResponse(**result)

    except Exception as error:
        raise HTTPException(
            status_code=503,
            detail=f"RAG service error: {str(error)}"
        )