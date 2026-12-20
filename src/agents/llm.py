from functools import lru_cache

from langchain_groq import ChatGroq

from src.config import GROQ_API_KEY, GROQ_MODEL


@lru_cache(maxsize=1)
def get_generation_llm() -> ChatGroq:
    """Initialize the answer generation model."""

    return ChatGroq(
        model=GROQ_MODEL,
        api_key=GROQ_API_KEY,
        temperature=0.1
    )


@lru_cache(maxsize=1)
def get_grader_llm() -> ChatGroq:
    """Initialize the grading and decision-making model."""

    return ChatGroq(
        model=GROQ_MODEL,
        api_key=GROQ_API_KEY,
        temperature=0
    )