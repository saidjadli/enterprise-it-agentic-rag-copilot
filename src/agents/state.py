from typing import Literal
from typing_extensions import TypedDict, NotRequired

from langchain_core.documents import Document


class AgentState(TypedDict):
    """Shared state of the Agentic RAG workflow."""

    # User input
    question: str

    # Internal retrieval
    current_query: NotRequired[str]
    documents: NotRequired[list[Document]]
    evidence_grade: NotRequired[Literal["good", "weak"]]
    grade_reason: NotRequired[str]

    # Public web retrieval
    web_topic: NotRequired[
        Literal["teams_status", "teams_guest_join", "none"]
    ]
    web_route_reason: NotRequired[str]
    web_documents: NotRequired[list[Document]]
    web_grade: NotRequired[Literal["good", "weak"]]
    web_grade_reason: NotRequired[str]
    web_route_checked: NotRequired[bool]

    # Query rewriting and retry
    retry_count: NotRequired[int]
    attempted_queries: NotRequired[list[str]]
    rewrite_reason: NotRequired[str]
    rewrite_ready: NotRequired[bool]

    # Final response
    answer: NotRequired[str]
    answer_source: NotRequired[Literal["kb", "web", "none"]]
    retrieved_sources: NotRequired[list[dict]]