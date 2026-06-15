"""Main banking agent implementation."""
from typing import Dict, Any
from pathlib import Path
import logging
from agents.base_agent import BaseAgent
from tools.faq_tool import make_faq_tool
from tools.branch_tool import make_branch_tool
from tools.web_search_tool import make_web_search_tool
from tools.dti_tool import make_dti_tool
from graph.workflow import build_workflow

logger = logging.getLogger(__name__)


class MainAgent(BaseAgent):
    def __init__(self, vector_store=None):
        prompt_path = Path(__file__).resolve().parents[1] / "prompts" / "agent_main.txt"
        # register tools
        tools = {
            "get_related_bank_faq": make_faq_tool(vector_store).func,
            "search_nearest_branch": make_branch_tool().func,
            "web_search": make_web_search_tool().func,
            "calculate_dti": make_dti_tool().func,
        }
        super().__init__(str(prompt_path), role="Main Banking Agent", tools=tools)
        self.vector_store = vector_store
        # build workflow graph
        self.graph = build_workflow(self, None)

    def handle(self, query: str, loan_agent=None) -> str:
        state = {
            "query": query,
            "last_agent_response": "",
            "tool_obervations": [],
            "num_steps": 0,
            "last_agent": "",
        }
        # attach loan agent to graph if provided
        self.graph = build_workflow(self, loan_agent)
        result = self.graph.invoke(state)
        return result.get("last_agent_response", "")

    def call(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """Node callable for graph: call this agent with the provided state."""
        prompt = self._load_prompt()
        input_prompt = (
            f"User query: {state.get('query','')}\n"
            f"Previous agent response:\n{state.get('last_agent_response','')}\n"
            f"Past tool observations:\n{'\n'.join(state.get('tool_obervations',[]))}\n"
            f"{prompt}"
        )
        response = self._call_llm(input_prompt)
        state["last_agent_response"] = response
        state["last_agent"] = "agent_main"
        state["num_steps"] = state.get("num_steps", 0) + 1
        logger.info("MainAgent response: %s", response)
        return state
from .base_agent import BaseAgent
class MainAgent(BaseAgent): pass
