"""
Shared Ollama LLM helper used by all agents.

All LLM calls go through chat() so switching the backend only requires
changing this one file.

Ollama must be running locally:  ollama serve
Model must be pulled first:      ollama pull llama3:latest
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import ollama

from utils.config import LLM_MAX_TOKENS, LLM_MODEL, LLM_TEMPERATURE, OLLAMA_BASE_URL
from utils.logger import get_logger

log = get_logger("utils.llm")

_client: ollama.Client | None = None


def _get_client() -> ollama.Client:
    global _client
    if _client is None:
        _client = ollama.Client(host=OLLAMA_BASE_URL)
    return _client


def check_ollama() -> tuple[bool, str]:
    """Return (ok, message). Used by Streamlit to surface status."""
    try:
        client = _get_client()
        models = client.list()
        names = [m.model for m in models.models]
        if LLM_MODEL not in names and LLM_MODEL.split(":")[0] not in [n.split(":")[0] for n in names]:
            return False, (
                f"Model '{LLM_MODEL}' not found in Ollama. "
                f"Run:  ollama pull {LLM_MODEL}\n"
                f"Available: {', '.join(names) or 'none'}"
            )
        return True, f"Ollama ready  |  model: {LLM_MODEL}  |  {OLLAMA_BASE_URL}"
    except Exception as exc:
        return False, (
            f"Cannot reach Ollama at {OLLAMA_BASE_URL}.\n"
            f"Start it with:  ollama serve\n"
            f"Error: {exc}"
        )


def chat(system_prompt: str, user_prompt: str) -> str:
    """
    Send a chat request to Ollama and return the response text.

    Raises RuntimeError if Ollama is unreachable or the model is missing.
    """
    client = _get_client()
    try:
        response = client.chat(
            model=LLM_MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user",   "content": user_prompt},
            ],
            options={
                "temperature": LLM_TEMPERATURE,
                "num_predict": LLM_MAX_TOKENS,
            },
        )
        return response["message"]["content"]
    except ollama.ResponseError as exc:
        if "model" in str(exc).lower() and "not found" in str(exc).lower():
            raise RuntimeError(
                f"Model '{LLM_MODEL}' is not pulled in Ollama. "
                f"Run:  ollama pull {LLM_MODEL}"
            ) from exc
        raise
    except Exception as exc:
        raise RuntimeError(
            f"Ollama call failed. Is 'ollama serve' running at {OLLAMA_BASE_URL}? "
            f"Error: {exc}"
        ) from exc
