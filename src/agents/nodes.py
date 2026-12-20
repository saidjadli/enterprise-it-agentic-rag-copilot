from datetime import datetime, timezone

from src.agents.state import AgentState

from src.agents.chains import (
    get_generation_chain,
    get_grader_chain,
    get_web_router_chain,
    get_web_grader_chain,
    get_rewrite_chain
)

from src.retrieval.vector_store import get_retriever

from src.retrieval.context import (
    format_context,
    format_web_context
)

from src.retrieval.web_search import search_public_web


def initialize_search(state: AgentState) -> dict:
    """Initialize the workflow state."""

    return {
        "current_query": state["question"],
        "retry_count": 0,
        "attempted_queries": [state["question"]],
        "web_route_checked": False,
        "rewrite_ready": False
    }


def retrieve_documents(state: AgentState) -> dict:
    """Retrieve relevant internal knowledge base documents."""

    documents = get_retriever().invoke(
        state["current_query"]
    )

    return {
        "documents": documents
    }


def grade_evidence(state: AgentState) -> dict:
    """Assess the sufficiency of internal documents."""

    documents = state.get("documents", [])

    if not documents:
        return {
            "evidence_grade": "weak",
            "grade_reason": "No documents were retrieved."
        }

    result = get_grader_chain().invoke({
        "question": state["question"],
        "context": format_context(documents)
    })

    parsed = result["parsed"]

    if parsed is None:
        return {
            "evidence_grade": "weak",
            "grade_reason": "Evidence grading output could not be validated."
        }

    return {
        "evidence_grade": parsed.grade,
        "grade_reason": parsed.reason
    }


def generate_kb_answer(state: AgentState) -> dict:
    """Generate an answer from internal documents."""

    documents = state["documents"]

    answer = get_generation_chain().invoke({
        "question": state["question"],
        "context": format_context(documents)
    })

    retrieved_sources = [
        {
            "reference": i,
            "file_name": doc.metadata["file_name"],
            "chunk_id": doc.metadata["chunk_id"]
        }
        for i, doc in enumerate(documents, start=1)
    ]

    return {
        "answer": answer,
        "answer_source": "kb",
        "retrieved_sources": retrieved_sources
    }


def route_web_search(state: AgentState) -> dict:
    """Determine whether a public web search is appropriate."""

    result = get_web_router_chain().invoke({
        "question": state["question"]
    })

    decision = result["parsed"]

    if decision is None:
        return {
            "web_topic": "none",
            "web_route_reason": "Routing output could not be validated.",
            "web_route_checked": True
        }

    return {
        "web_topic": decision.topic,
        "web_route_reason": decision.reason,
        "web_route_checked": True
    }


def retrieve_web_documents(state: AgentState) -> dict:
    """Retrieve documents from approved public web sources."""

    documents = search_public_web(
        state["web_topic"]
    )

    return {
        "web_documents": documents
    }


def grade_web_evidence(state: AgentState) -> dict:
    """Assess the sufficiency of public web documents."""

    documents = state.get("web_documents", [])

    if not documents:
        return {
            "web_grade": "weak",
            "web_grade_reason": "No approved web sources were retrieved."
        }

    result = get_web_grader_chain().invoke({
        "question": state["question"],
        "context": format_web_context(documents),
        "current_time": datetime.now(timezone.utc).isoformat()
    })

    parsed = result["parsed"]

    if parsed is None:
        return {
            "web_grade": "weak",
            "web_grade_reason": "Web grading output could not be validated."
        }

    return {
        "web_grade": parsed.grade,
        "web_grade_reason": parsed.reason
    }


def generate_web_answer(state: AgentState) -> dict:
    """Generate an answer from public web documents."""

    documents = state["web_documents"]

    answer = get_generation_chain().invoke({
        "question": state["question"],
        "context": format_web_context(documents)
    })

    retrieved_sources = [
        {
            "reference": i,
            "title": doc.metadata["title"],
            "url": doc.metadata["source"]
        }
        for i, doc in enumerate(documents, start=1)
    ]

    return {
        "answer": answer,
        "answer_source": "web",
        "retrieved_sources": retrieved_sources
    }


def rewrite_query(state: AgentState) -> dict:
    """Rewrite an unsuccessful internal search query."""

    result = get_rewrite_chain().invoke({
        "question": state["question"],
        "current_query": state["current_query"],
        "grade_reason": state.get("grade_reason", "")
    })

    parsed = result["parsed"]

    retry_count = state["retry_count"] + 1

    if parsed is None:
        return {
            "retry_count": retry_count,
            "rewrite_ready": False,
            "rewrite_reason": "Rewritten query could not be validated."
        }

    new_query = parsed.query.strip()

    attempted_queries = state["attempted_queries"]

    normalized_queries = {
        " ".join(query.lower().split())
        for query in attempted_queries
    }

    normalized_new_query = " ".join(
        new_query.lower().split()
    )

    if (
        not normalized_new_query
        or normalized_new_query in normalized_queries
    ):
        return {
            "retry_count": retry_count,
            "rewrite_ready": False,
            "rewrite_reason": "No new valid search query was generated."
        }

    return {
        "current_query": new_query,
        "retry_count": retry_count,
        "attempted_queries": attempted_queries + [new_query],
        "rewrite_reason": parsed.reason,
        "rewrite_ready": True
    }


def final_abstention(state: AgentState) -> dict:
    """Return a safe response when evidence is insufficient."""

    return {
        "answer": (
            "I could not find sufficient reliable evidence "
            "to answer your question. For company-specific "
            "IT issues, please contact the IT Service Desk."
        ),
        "retrieved_sources": [],
        "answer_source": "none"
    }