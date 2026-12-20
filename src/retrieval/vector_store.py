from functools import lru_cache

from pinecone import Pinecone
from langchain_pinecone import PineconeVectorStore
from langchain_core.vectorstores import VectorStoreRetriever

from src.config import (
    PINECONE_API_KEY,
    PINECONE_INDEX_NAME,
    PINECONE_NAMESPACE
)

from src.retrieval.embeddings import get_embedding_model


@lru_cache(maxsize=1)
def get_vector_store() -> PineconeVectorStore:
    """Connect to the existing Pinecone vector store."""

    pc = Pinecone(api_key=PINECONE_API_KEY)

    index = pc.Index(PINECONE_INDEX_NAME)

    return PineconeVectorStore(
        index=index,
        embedding=get_embedding_model(),
        text_key="text",
        namespace=PINECONE_NAMESPACE
    )


def get_retriever(k: int = 3) -> VectorStoreRetriever:
    """Create a similarity-based document retriever."""

    return get_vector_store().as_retriever(
        search_type="similarity",
        search_kwargs={"k": k}
    )