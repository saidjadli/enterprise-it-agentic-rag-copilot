from collections import Counter

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200


def split_documents(
    documents: list[Document]
) -> list[Document]:
    """Split documents into chunks with deterministic IDs."""

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        length_function=len
    )

    chunks = text_splitter.split_documents(documents)

    chunk_counts = Counter()

    for chunk in chunks:

        source = chunk.metadata["source"]

        chunk_counts[source] += 1

        chunk.metadata["chunk_id"] = (
            f"{source}::chunk_{chunk_counts[source]:03d}"
        )

    return chunks