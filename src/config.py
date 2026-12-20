import os
from pathlib import Path

from dotenv import load_dotenv

MAX_RETRIES = 1
GRAPH_RECURSION_LIMIT = 20

# LangSmith 
LANGSMITH_TRACING = (
    os.getenv("LANGSMITH_TRACING", "false").lower() == "true"
)

LANGSMITH_PROJECT = os.getenv(
    "LANGSMITH_PROJECT",
    "enterprise-it-agentic-rag-copilot"
)

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
KNOWLEDGE_BASE_DIR = PROJECT_ROOT / "data" / "knowledge_base"

# Load environment variables
load_dotenv(PROJECT_ROOT / ".env")


# API credentials
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
LANGSMITH_API_KEY = os.getenv("LANGSMITH_API_KEY")


# Model configuration
GROQ_MODEL = os.getenv("GROQ_MODEL")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL")


# Vector database configuration
PINECONE_INDEX_NAME = os.getenv("PINECONE_INDEX_NAME")
PINECONE_NAMESPACE = os.getenv("PINECONE_NAMESPACE")


# Validate API credentials without exposing secrets
def validate_api_keys():
    required_keys = [
        "GROQ_API_KEY",
        "PINECONE_API_KEY",
        "TAVILY_API_KEY",
        "LANGSMITH_API_KEY",
    ]

    for key in required_keys:
        status = "Configured" if os.getenv(key) else "Missing"
        print(f"{key}: {status}")


if __name__ == "__main__":
    validate_api_keys()