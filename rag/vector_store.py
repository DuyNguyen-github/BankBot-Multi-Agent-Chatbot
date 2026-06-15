"""Chromadb-backed vector store utilities."""
from typing import List, Any
from chromadb.utils.embedding_functions import ONNXMiniLM_L6_V2
import chromadb
from chromadb.config import Settings
from pathlib import Path
import logging

logger = logging.getLogger(__name__)


class VectorStore:
    def __init__(self, path: str = "vector_db"):
        self.path = Path(path)
        client_settings = Settings()
        # Use persistent client that stores files in provided folder
        self.client = chromadb.PersistentClient(str(self.path))
        # Use ONNX embedding by default
        try:
            ef = ONNXMiniLM_L6_V2(preferred_providers=["CPUExecutionProvider"])
        except Exception:
            ef = None
        self.collection = self.client.get_or_create_collection(name="bank_faq", embedding_function=ef)

    def add(self, ids: List[str], documents: List[str], metadatas: List[dict]):
        logger.info("Adding %s documents to vector store", len(documents))
        self.collection.add(ids=ids, documents=documents, metadatas=metadatas)

    def query(self, query: str, n_results: int = 3) -> Any:
        logger.info("Querying vector store: %s", query)
        results = self.collection.query(query_texts=[query], n_results=n_results)
        # return documents list for simplicity
        return results.get("documents", [])
class BankFAQVectorStore: pass
