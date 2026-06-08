from __future__ import annotations

import os
from typing import Any

import requests


OLLAMA_URL = os.getenv("UNITAB_OLLAMA_URL", "http://localhost:11434").rstrip("/")
OLLAMA_MODEL = os.getenv("UNITAB_OLLAMA_MODEL", "llama3.1:8b-instruct")
REQUEST_TIMEOUT = 90


SMART_DICTIONARY_SYSTEM = """You are UniTab Paper, a concise academic reading assistant.
Explain terms in the context of the supplied research-paper excerpt.
Do not translate the whole passage.
Do not give a generic dictionary definition when the paper context implies a technical meaning.
Use precise academic language, but keep it accessible for a graduate student.
Return:
1. Contextual meaning
2. Why it matters in this paper
3. One short reading tip
Keep the answer under 140 words."""


FLASH_SUMMARY_SYSTEM = """You are UniTab Paper, a concise academic paper summarizer.
Summarize only from the supplied extracted text.
Do not invent citations, results, datasets, or claims.
Return exactly:
TL;DR:
- three short lines

Methods:
- 2 to 4 bullets

Contributions:
- 2 to 4 bullets
Keep the answer compact."""


def ollama_chat(system_prompt: str, user_prompt: str) -> str:
    payload: dict[str, Any] = {
        "model": OLLAMA_MODEL,
        "stream": False,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "options": {
            "temperature": 0.2,
            "num_ctx": 8192,
        },
    }

    try:
        response = requests.post(
            f"{OLLAMA_URL}/api/chat",
            json=payload,
            timeout=REQUEST_TIMEOUT,
        )
        response.raise_for_status()
    except requests.RequestException as exc:
        return (
            "Local model server is not available yet.\n\n"
            f"Expected Ollama at `{OLLAMA_URL}` using model `{OLLAMA_MODEL}`.\n"
            "Start it with `ollama serve` and pull a <=32B instruct model such as "
            "`llama3.1:8b-instruct`, then try again.\n\n"
            f"Connection detail: {exc}"
        )

    data = response.json()
    return (
        data.get("message", {}).get("content", "").strip()
        or "The model returned an empty response."
    )


def explain_term(term: str, paper_text: str) -> str:
    if not term.strip():
        return "Enter a word or phrase from the active paper."
    if not paper_text.strip():
        return "Upload and select a paper first so the explanation can use real context."

    excerpt = paper_text[:16_000]
    prompt = f"""Active paper excerpt:
{excerpt}

Term or phrase to explain:
{term.strip()}

Explain the term using the paper context and likely scientific field."""
    return ollama_chat(SMART_DICTIONARY_SYSTEM, prompt)


def summarize_paper(paper_text: str) -> str:
    if not paper_text.strip():
        return "Upload and select a paper first."

    excerpt = paper_text[:28_000]
    prompt = f"""Extracted paper text:
{excerpt}

Create the requested compact academic summary."""
    return ollama_chat(FLASH_SUMMARY_SYSTEM, prompt)
