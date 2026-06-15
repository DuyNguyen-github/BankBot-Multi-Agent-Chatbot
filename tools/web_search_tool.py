"""Simple web search tool (placeholder)."""
from typing import Dict, Any
import logging
from langchain.tools import Tool

logger = logging.getLogger(__name__)


def make_web_search_tool() -> Tool:
    def _fn(query: str) -> Dict[str, Any]:
        logger.info("Web search tool called for query: %s", query)
        # Placeholder implementation - replace with real connector if available
        sample = (
            "Sample return from web: Ngân hàng TMCP Sài Gòn – Hà Nội (SHB), thành lập năm 1993..."
        )
        return {"context": sample, "source": "Web Search"}

    return Tool.from_function(func=_fn, name="web_search", description="Perform a web search.")
def web_search(q:str): return 'not implemented'
