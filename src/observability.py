from functools import lru_cache
from time import perf_counter
from uuid import uuid4

import langsmith as ls

from src.agents.graph import run_agent

from src.config import (
    LANGSMITH_API_KEY,
    LANGSMITH_TRACING,
    LANGSMITH_PROJECT,
    GROQ_MODEL,
    EMBEDDING_MODEL,
    MAX_RETRIES
)


@lru_cache(maxsize=1)
def get_langsmith_client() -> ls.Client:
    """Initialize the LangSmith client."""

    if not LANGSMITH_API_KEY:
        raise ValueError("LANGSMITH_API_KEY is not configured.")

    return ls.Client(
        api_key=LANGSMITH_API_KEY
    )


def run_traced_agent(question: str) -> dict:
    """Execute the agent with optional LangSmith tracing."""

    request_id = uuid4()

    config = {
        "run_id": request_id,
        "run_name": "Enterprise IT Support Agentic RAG",
        "tags": [
            "agentic-rag",
            "enterprise-it-support"
        ],
        "metadata": {
            "workflow_version": "1.0",
            "llm_model": GROQ_MODEL,
            "embedding_model": EMBEDDING_MODEL,
            "max_retries": MAX_RETRIES
        }
    }

    client = (
        get_langsmith_client()
        if LANGSMITH_TRACING
        else None
    )

    start_time = perf_counter()

    with ls.tracing_context(
        enabled=LANGSMITH_TRACING,
        project_name=LANGSMITH_PROJECT,
        client=client
    ):

        result = run_agent(
            question,
            config=config
        )

    latency = perf_counter() - start_time

    return {
        "request_id": str(request_id),
        "trace_id": (
            str(request_id)
            if LANGSMITH_TRACING
            else None
        ),
        "question": result["question"],
        "answer": result["answer"],
        "answer_source": result["answer_source"],
        "retrieved_sources": result.get("retrieved_sources", []),
        "retry_count": result["retry_count"],
        "latency_seconds": round(latency, 3)
    }