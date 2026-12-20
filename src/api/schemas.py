from typing import Literal
from uuid import UUID

from pydantic import BaseModel, Field, field_validator


class ChatRequest(BaseModel):
    """Incoming chat request."""

    question: str = Field(
        min_length=1,
        max_length=2000,
        description="The user's IT support question."
    )

    @field_validator("question")
    @classmethod
    def validate_question(cls, value: str) -> str:

        value = value.strip()

        if not value:
            raise ValueError("Question cannot be empty.")

        return value


class KBSource(BaseModel):
    """Internal knowledge base document reference."""

    reference: int
    file_name: str
    chunk_id: str


class WebSource(BaseModel):
    """Public web document reference."""

    reference: int
    title: str
    url: str


class ChatResponse(BaseModel):
    """Structured agent response."""

    request_id: UUID
    trace_id: UUID | None = None

    question: str
    answer: str

    answer_source: Literal["kb", "web", "none"]

    retrieved_sources: list[KBSource | WebSource]

    retry_count: int = Field(ge=0)

    latency_seconds: float = Field(ge=0)


class HealthResponse(BaseModel):
    """API health status."""

    status: Literal["ok"] = "ok"
    service: str