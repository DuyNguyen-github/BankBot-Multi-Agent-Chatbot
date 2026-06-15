"""Ollama LLM wrapper using langchain_ollama."""
from dotenv import load_dotenv
import os
from typing import Any
from langchain_ollama import ChatOllama
from config.settings import settings

load_dotenv()


def get_llm(**overrides: Any) -> ChatOllama:
    model = os.getenv("OLLAMA_MODEL", settings.OLLAMA_MODEL)
    params = {"model": model, "temperature": 0}
    params.update(overrides)
    return ChatOllama(**params)
