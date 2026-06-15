"""Base agent classes and utilities."""
from typing import Dict, Any, List
from pathlib import Path
import logging
from llm.ollama import get_llm

logger = logging.getLogger(__name__)


class BaseAgent:
    """Minimal base agent that uses a prompt file and an LLM."""

    def __init__(self, prompt_path: str, role: str, tools: Dict[str, callable] | None = None):
        self.prompt_path = Path(prompt_path)
        self.role = role
        self.tools = tools or {}
        self.llm = get_llm()

    def _load_prompt(self) -> str:
        return self.prompt_path.read_text(encoding="utf-8")

    def _call_llm(self, prompt: str) -> str:
        # Try a few call patterns for compatibility
        try:
            return self.llm.predict(prompt)
        except Exception:
            pass
        try:
            return self.llm(prompt)
        except Exception:
            pass
        try:
            # Chat models may accept messages
            messages = [{"role": "system", "content": self.role}, {"role": "user", "content": prompt}]
            return self.llm.generate(messages=messages).generations[0][0].text
        except Exception:
            logger.exception("LLM call failed")
            return ""

    def parse_action(self, text: str) -> Dict[str, Any]:
        """Extract ACTION and ARGUMENTS or HANDOFF or ANSWER from model text."""
        out = {"action": None, "arguments": None, "handoff": None, "answer": None}
        if "ACTION:" in text:
            try:
                name = text.split("ACTION:")[1].splitlines()[0].strip()
                out["action"] = name
            except Exception:
                pass
        if "ARGUMENTS:" in text:
            try:
                args = text.split("ARGUMENTS:")[1].strip()
                out["arguments"] = args
            except Exception:
                pass
        if "HANDOFF:" in text:
            try:
                out["handoff"] = text.split("HANDOFF:")[1].splitlines()[0].strip()
            except Exception:
                pass
        if "ANSWER:" in text:
            try:
                out["answer"] = text.split("ANSWER:")[1].strip()
            except Exception:
                pass
        return out
class BaseAgent: pass
