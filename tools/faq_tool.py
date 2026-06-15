"""FAQ retrieval tool backed by local ChromaDB vector store."""
from typing import Dict, Any
import logging
from langchain.tools import Tool
from rag.vector_store import VectorStore

logger = logging.getLogger(__name__)


def make_faq_tool(vs: VectorStore) -> Tool:
    def _fn(query: str) -> Dict[str, Any]:
        """Query the FAQ vector store and return the best match."""
        logger.info("FAQ tool called for query: %s", query)
        results = vs.query(query, n_results=3)
        return {"context": results, "source": "Bank FAQ Knowledge Base"}

    return Tool.from_function(func=_fn, name="get_related_bank_faq", description="Retrieve relevant bank FAQ in knowledge base.")
def get_related_bank_faq(q:str): return []
