
from pydantic import BaseModel


class ChunkPreview(BaseModel):
    page_number: int
    chunk_index: int
    text: str


class DocumentUploadResponse(BaseModel):
    filename: str
    total_pages: int
    extracted_characters: int
    total_chunks: int
    preview_chunks: list[ChunkPreview]
    document_id: str
    stored_chunks: int
