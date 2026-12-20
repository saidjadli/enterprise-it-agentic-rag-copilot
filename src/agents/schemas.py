from typing import Literal

from pydantic import BaseModel, Field


class EvidenceGrade(BaseModel):
    """Structured output for evidence assessment."""

    grade: Literal["good", "weak"] = Field(
        description="Whether the evidence is sufficient."
    )

    reason: str = Field(
        description="A short explanation of the evidence assessment."
    )


class WebSearchDecision(BaseModel):
    """Structured output for public web routing."""

    topic: Literal[
        "teams_status",
        "teams_guest_join",
        "none"
    ] = Field(
        description="Select an approved public search topic or none."
    )

    reason: str = Field(
        description="A short explanation of the routing decision."
    )


class QueryRewrite(BaseModel):
    """Structured output for query rewriting."""

    query: str = Field(
        min_length=1,
        description="An improved query for semantic retrieval."
    )

    reason: str = Field(
        description="A short explanation of the query improvement."
    )