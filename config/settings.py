from dataclasses import dataclass
import os
from pathlib import Path


@dataclass
class Settings:
    OLLAMA_MODEL: str = os.getenv("OLLAMA_MODEL", "qwen2.5:7b")
    VECTOR_DB_PATH: str = os.getenv("VECTOR_DB_PATH", "vector_db")
    CHROMA_PERSIST_DIR: str = os.getenv("CHROMA_PERSIST_DIR", "vector_db")
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")


settings = Settings()
import os
from dotenv import load_dotenv
load_dotenv()
