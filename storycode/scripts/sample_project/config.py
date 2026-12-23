"""Settings for the little document Q&A app."""
import os

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
EMBED_MODEL = "text-embedding-3-small"
CHAT_MODEL = "gpt-4o-mini"
DOCS_DIR = "docs"
TOP_K = 4
