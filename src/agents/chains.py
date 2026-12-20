from functools import lru_cache

from langchain_core.output_parsers import StrOutputParser

from src.agents.llm import (
    get_generation_llm,
    get_grader_llm
)

from src.agents.schemas import (
    EvidenceGrade,
    WebSearchDecision,
    QueryRewrite
)

from src.prompts.templates import (
    RAG_PROMPT,
    GRADER_PROMPT,
    WEB_ROUTER_PROMPT,
    WEB_GRADER_PROMPT,
    REWRITE_PROMPT
)


@lru_cache(maxsize=1)
def get_generation_chain():
    """Build the answer generation chain."""

    return (
        RAG_PROMPT
        | get_generation_llm()
        | StrOutputParser()
    )


@lru_cache(maxsize=1)
def get_grader_chain():
    """Build the internal evidence grading chain."""

    structured_llm = get_grader_llm().with_structured_output(
        EvidenceGrade,
        method="json_mode",
        include_raw=True
    )

    return GRADER_PROMPT | structured_llm


@lru_cache(maxsize=1)
def get_web_router_chain():
    """Build the public web routing chain."""

    structured_llm = get_grader_llm().with_structured_output(
        WebSearchDecision,
        method="json_mode",
        include_raw=True
    )

    return WEB_ROUTER_PROMPT | structured_llm


@lru_cache(maxsize=1)
def get_web_grader_chain():
    """Build the web evidence grading chain."""

    structured_llm = get_grader_llm().with_structured_output(
        EvidenceGrade,
        method="json_mode",
        include_raw=True
    )

    return WEB_GRADER_PROMPT | structured_llm


@lru_cache(maxsize=1)
def get_rewrite_chain():
    """Build the query rewriting chain."""

    structured_llm = get_grader_llm().with_structured_output(
        QueryRewrite,
        method="json_mode",
        include_raw=True
    )

    return REWRITE_PROMPT | structured_llm