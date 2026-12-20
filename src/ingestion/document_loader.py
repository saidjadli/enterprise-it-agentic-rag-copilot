from pathlib import Path

from langchain_core.documents import Document

from src.config import KNOWLEDGE_BASE_DIR


PROJECT_ROOT = Path(__file__).resolve().parents[2]

SUPPORTED_EXTENSIONS = {".md", ".txt"}


def load_documents() -> list[Document]:
    """Load supported documents from the knowledge base."""

    knowledge_base_dir = Path(KNOWLEDGE_BASE_DIR).resolve()

    if not knowledge_base_dir.is_dir():
        raise FileNotFoundError(
            f"Knowledge base directory not found: {knowledge_base_dir}"
        )

    file_paths = sorted(
        path for path in knowledge_base_dir.iterdir()
        if path.is_file()
        and path.suffix.lower() in SUPPORTED_EXTENSIONS
    )

    documents = []

    for file_path in file_paths:

        content = file_path.read_text(encoding="utf-8")

        if not content.strip():
            continue

        document = Document(
            page_content=content,
            metadata={
                "source": file_path.relative_to(PROJECT_ROOT).as_posix(),
                "file_name": file_path.name,
                "file_type": file_path.suffix.lower()
            }
        )

        documents.append(document)

    return documents