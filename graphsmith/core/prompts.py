"""Prompt and provider configuration data for generated projects."""

from __future__ import annotations

LLM_CONFIG = {
    "openai": {
        "import_line": "from langchain_openai import ChatOpenAI",
        "model_class": "ChatOpenAI",
        "env_lines": [
            "OPENAI_API_KEY=your_openai_api_key_here",
            "OPENAI_MODEL=gpt-4o-mini",
        ],
        "default_model": "gpt-4o-mini",
    },
    "ollama": {
        "import_line": "from langchain_ollama import OllamaLLM",
        "model_class": "OllamaLLM",
        "env_lines": [
            "OLLAMA_BASE_URL=http://localhost:11434",
            "OLLAMA_MODEL=llama3.1",
        ],
        "default_model": "llama3.1",
    },
}

BASIC_SYSTEM_PROMPT = (
    "You are a helpful AI assistant built with LangGraph. "
    "Answer clearly and concisely."
)

MULTI_AGENT_SYSTEM_PROMPT = (
    "You are one step in a sequential multi-agent LangGraph workflow. "
    "Improve the shared message before passing it along."
)
