from typing import Literal

from src.config import MAX_RETRIES
from src.agents.state import AgentState
from src.retrieval.web_search import PUBLIC_SEARCH_QUERIES


def route_after_internal_grade(
    state: AgentState
) -> Literal[
    "generate_kb_answer",
    "route_web_search",
    "rewrite_query",
    "final_abstention"
]:
    """Choose the next step after internal evidence grading."""

    if state["evidence_grade"] == "good":
        return "generate_kb_answer"

    if not state["web_route_checked"]:
        return "route_web_search"

    if state["retry_count"] < MAX_RETRIES:
        return "rewrite_query"

    return "final_abstention"


def route_after_web_decision(
    state: AgentState
) -> Literal[
    "retrieve_web_documents",
    "rewrite_query",
    "final_abstention"
]:
    """Choose the next step after public web routing."""

    if state["web_topic"] in PUBLIC_SEARCH_QUERIES:
        return "retrieve_web_documents"

    if state["retry_count"] < MAX_RETRIES:
        return "rewrite_query"

    return "final_abstention"


def route_after_web_grade(
    state: AgentState
) -> Literal[
    "generate_web_answer",
    "rewrite_query",
    "final_abstention"
]:
    """Choose the next step after web evidence grading."""

    if state["web_grade"] == "good":
        return "generate_web_answer"

    if state["retry_count"] < MAX_RETRIES:
        return "rewrite_query"

    return "final_abstention"


def route_after_rewrite(
    state: AgentState
) -> Literal[
    "retrieve_documents",
    "final_abstention"
]:
    """Determine whether another retrieval attempt is possible."""

    if state["rewrite_ready"]:
        return "retrieve_documents"

    return "final_abstention"