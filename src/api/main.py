import logging

from fastapi import FastAPI, HTTPException, status

from src.api.schemas import (
    ChatRequest,
    ChatResponse,
    HealthResponse
)

from src.observability import run_traced_agent


logger = logging.getLogger(__name__)


app = FastAPI(
    title="Enterprise IT Support Agentic RAG Copilot",
    description=(
        "An intelligent IT support assistant powered by "
        "LangChain, LangGraph, LangSmith, Pinecone and Tavily."
    ),
    version="1.0.0"
)


@app.get(
    "/health",
    response_model=HealthResponse,
    tags=["Health"]
)
def health_check() -> HealthResponse:
    """Check whether the API is running."""

    return HealthResponse(
        status="ok",
        service="enterprise-it-support-agentic-rag"
    )


@app.post(
    "/api/v1/chat",
    response_model=ChatResponse,
    tags=["Chat"]
)
def chat(request: ChatRequest) -> ChatResponse:
    """Process an IT support question."""

    try:

        result = run_traced_agent(
            request.question
        )

        return ChatResponse.model_validate(result)

    except Exception as exc:

        logger.error(
            "Agent execution failed: %s",
            type(exc).__name__
        )

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while processing the request."
        ) from exc