"""Graph node helpers (kept for compatibility)."""
from typing import Dict, Any


def passthrough(state: Dict[str, Any]) -> Dict[str, Any]:
    return state
def router(state): return state
