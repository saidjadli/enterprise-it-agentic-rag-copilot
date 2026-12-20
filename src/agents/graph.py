from functools import lru_cache

from langgraph.graph import StateGraph, START, END
from langchain_core.runnables import RunnableConfig
from src.config import GRAPH_RECURSION_LIMIT

from src.agents.state import AgentState

from src.agents.nodes import (
    initialize_search,
    retrieve_documents,
    grade_evidence,
    generate_kb_answer,
    route_web_search,
    retrieve_web_documents,
    grade_web_evidence,
    generate_web_answer,
    rewrite_query,
    final_abstention
)

from src.agents.edges import (
    route_after_internal_grade,
    route_after_web_decision,
    route_after_web_grade,
    route_after_rewrite
)


@lru_cache(maxsize=1)
def get_agentic_rag_graph():
    """Build and compile the Agentic RAG workflow."""

    workflow = StateGraph(AgentState)

    # Register nodes
    nodes = {
        "initialize_search": initialize_search,
        "retrieve_documents": retrieve_documents,
        "grade_evidence": grade_evidence,
        "generate_kb_answer": generate_kb_answer,
        "route_web_search": route_web_search,
        "retrieve_web_documents": retrieve_web_documents,
        "grade_web_evidence": grade_web_evidence,
        "generate_web_answer": generate_web_answer,
        "rewrite_query": rewrite_query,
        "final_abstention": final_abstention
    }

    for name, function in nodes.items():
        workflow.add_node(name, function)

    # Entry point
    workflow.add_edge(START, "initialize_search")

    # Internal retrieval
    workflow.add_edge(
        "initialize_search",
        "retrieve_documents"
    )

    workflow.add_edge(
        "retrieve_documents",
        "grade_evidence"
    )

    workflow.add_conditional_edges(
        "grade_evidence",
        route_after_internal_grade
    )

    # Public web routing
    workflow.add_conditional_edges(
        "route_web_search",
        route_after_web_decision
    )

    workflow.add_edge(
        "retrieve_web_documents",
        "grade_web_evidence"
    )

    workflow.add_conditional_edges(
        "grade_web_evidence",
        route_after_web_grade
    )

    # Query rewriting
    workflow.add_conditional_edges(
        "rewrite_query",
        route_after_rewrite
    )

    # Termination
    workflow.add_edge("generate_kb_answer", END)
    workflow.add_edge("generate_web_answer", END)
    workflow.add_edge("final_abstention", END)

    return workflow.compile()


def run_agent(
    question: str,
    *,
    config: RunnableConfig | None = None
) -> dict:
    """Execute the Agentic RAG workflow."""

    question = question.strip()

    if not question:
        raise ValueError("Question cannot be empty.")

    graph = get_agentic_rag_graph()

    run_config: RunnableConfig = {
        **(config or {}),
        "recursion_limit": GRAPH_RECURSION_LIMIT
    }

    return graph.invoke(
        {"question": question},
        config=run_config
    )