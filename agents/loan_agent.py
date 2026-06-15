"""Loan expert agent implementation."""
from typing import Dict, Any
from pathlib import Path
import logging
from agents.base_agent import BaseAgent
from tools.dti_tool import make_dti_tool

logger = logging.getLogger(__name__)


class LoanAgent(BaseAgent):
    def __init__(self, vector_store=None):
        prompt_path = Path(__file__).resolve().parents[1] / "prompts" / "agent_loan.txt"
        tools = {"calculate_dti": make_dti_tool().func}
        super().__init__(str(prompt_path), role="Loan Expert Agent", tools=tools)

    def handle(self, query: str) -> str:
        state = {"query": query, "last_agent_response": "", "tool_obervations": [], "num_steps": 0}
        result = self.call(state)
        return result.get("last_agent_response", "")

    def call(self, state: Dict[str, Any]) -> Dict[str, Any]:
        prompt = self._load_prompt()
        input_prompt = (
            f"User query: {state.get('query','')}\n"
            f"Past tool observations:\n{'\n'.join(state.get('tool_obervations',[]))}\n"
            f"{prompt}"
        )
        response = self._call_llm(input_prompt)
        state["last_agent_response"] = response
        state["last_agent"] = "agent_loan"
        state["num_steps"] = state.get("num_steps", 0) + 1
        logger.info("LoanAgent response: %s", response)
        return state
from .base_agent import BaseAgent
class LoanAgent(BaseAgent): pass
