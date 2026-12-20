import argparse

from transformers import AutoTokenizer

from src.config import EMBEDDING_MODEL
from src.ingestion.document_loader import load_documents
from src.ingestion.text_splitter import (
    split_documents,
    CHUNK_SIZE
)
from src.retrieval.vector_store import get_vector_store


MAX_EMBEDDING_TOKENS = 256


def run_ingestion(upload: bool = False) -> None:
    """Load, split, validate and optionally index documents."""

    # 1. Load documents
    documents = load_documents()

    if not documents:
        raise ValueError("No documents were loaded.")

    print(f"Loaded documents: {len(documents)}")

    # 2. Split documents
    chunks = split_documents(documents)

    if not chunks:
        raise ValueError("No chunks were generated.")

    print(f"Generated chunks: {len(chunks)}")

    # 3. Validate chunks
    chunk_ids = [
        chunk.metadata["chunk_id"]
        for chunk in chunks
    ]

    if len(set(chunk_ids)) != len(chunk_ids):
        raise ValueError("Duplicate chunk IDs detected.")

    if any(len(chunk.page_content) > CHUNK_SIZE for chunk in chunks):
        raise ValueError("Chunk size limit exceeded.")

    print("Chunk validation successful.")

    # 4. Dry run
    if not upload:
        print("Dry run completed. Pinecone was not modified.")
        return

    # 5. Validate embedding token lengths
    tokenizer = AutoTokenizer.from_pretrained(EMBEDDING_MODEL)

    token_counts = [
        len(tokenizer.encode(
            chunk.page_content,
            add_special_tokens=True,
            truncation=False
        ))
        for chunk in chunks
    ]

    if max(token_counts) > MAX_EMBEDDING_TOKENS:
        raise ValueError("Embedding token limit exceeded.")

    print(f"Maximum token count: {max(token_counts)}")

    # 6. Index documents
    vector_store = get_vector_store()

    uploaded_ids = vector_store.add_documents(
        documents=chunks,
        ids=chunk_ids
    )

    print(f"Submitted chunks: {len(uploaded_ids)}")
    print("Ingestion pipeline completed.")


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="NovaRetail knowledge base ingestion pipeline."
    )

    parser.add_argument(
        "--upload",
        action="store_true",
        help="Upload documents to Pinecone."
    )

    args = parser.parse_args()

    run_ingestion(upload=args.upload)