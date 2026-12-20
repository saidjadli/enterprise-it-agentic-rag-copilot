from functools import lru_cache
from urllib.parse import urlparse

from langchain_core.documents import Document
from langchain_tavily import TavilySearch

from src.config import TAVILY_API_KEY


APPROVED_WEB_DOMAINS = [
    "support.microsoft.com",
    "learn.microsoft.com",
    "status.cloud.microsoft"
]


PUBLIC_SEARCH_QUERIES = {
    "teams_status": (
        "Microsoft Teams current public service health status"
    ),
    "teams_guest_join": (
        "Microsoft Teams official guide join a meeting without an account"
    )
}


@lru_cache(maxsize=1)
def get_web_search_tool() -> TavilySearch:
    """Initialize and cache the Tavily search tool."""

    if not TAVILY_API_KEY:
        raise ValueError("TAVILY_API_KEY is not configured.")

    return TavilySearch(
        max_results=3,
        search_depth="basic",
        include_domains=APPROVED_WEB_DOMAINS,
        include_answer=False
    )


def search_public_web(topic: str) -> list[Document]:
    """Retrieve documents for an approved public search topic."""

    query = PUBLIC_SEARCH_QUERIES.get(topic)

    if query is None:
        return []

    search_tool = get_web_search_tool()

    response = search_tool.invoke({
        "query": query
    })

    if not isinstance(response, dict):
        raise RuntimeError("Unexpected Tavily response format.")

    documents = []

    for result in response.get("results", []):

        url = result.get("url", "")
        parsed_url = urlparse(url)
        content = result.get("content") or ""

        if parsed_url.scheme != "https":
            continue

        if parsed_url.hostname not in APPROVED_WEB_DOMAINS:
            continue

        if not content.strip():
            continue

        documents.append(
            Document(
                page_content=content,
                metadata={
                    "source": url,
                    "title": result.get("title", ""),
                    "source_type": "web",
                    "score": result.get("score", 0)
                }
            )
        )

    return documents