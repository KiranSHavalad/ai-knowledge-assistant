
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        max_length=2000,
        description="Question asked by the user"
    )


class ChatResponse(BaseModel):
    question: str
    answer: str
    model: str
