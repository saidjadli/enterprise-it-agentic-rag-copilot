from langchain_core.documents import Document


def format_context(documents: list[Document]) -> str:
    """Format internal knowledge base documents."""

    return "\n\n".join(
        f"[{i}] Source: {doc.metadata['file_name']}\n"
        f"{doc.page_content}"
        for i, doc in enumerate(documents, start=1)
    )


def format_web_context(documents: list[Document]) -> str:
    """Format public web documents."""

    return "\n\n".join(
        f"[{i}] Title: {doc.metadata['title']}\n"
        f"URL: {doc.metadata['source']}\n"
        f"{doc.page_content}"
        for i, doc in enumerate(documents, start=1)
    )