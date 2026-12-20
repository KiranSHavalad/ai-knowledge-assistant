from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        max_length=2000
    )


class ChatResponse(BaseModel):
    question: str
    answer: str
    model: str


class SourceReference(BaseModel):
    filename: str
    page_number: int
    distance: float


class RAGChatResponse(BaseModel):
    question: str
    answer: str
    sources: list[SourceReference]