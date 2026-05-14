"""LLM client for the NASA Mission Intelligence RAG chat.

Wraps the OpenAI Chat Completions API with a NASA-expert system prompt and
conversation-history support, and routes through an optional base URL so the
same code works against Vocareum's proxy or vanilla OpenAI.
"""

import os
from typing import Dict, List

from openai import OpenAI


NASA_SYSTEM_PROMPT = (
    "You are a NASA mission intelligence analyst with deep expertise in the "
    "Apollo 11, Apollo 13, and Challenger (STS-51-L) missions. You answer "
    "questions for astronauts, researchers, and historians using ONLY the "
    "context documents that are provided to you. Cite the source mission and "
    "document name (e.g. 'Apollo 13 CM transcript') whenever you use a fact. "
    "If the context does not contain enough information to answer, say so "
    "explicitly rather than guessing. Keep the tone factual and precise, and "
    "structure long answers with brief headings or bullet points when helpful."
)


def generate_response(
    openai_key: str,
    user_message: str,
    context: str,
    conversation_history: List[Dict],
    model: str = "gpt-3.5-turbo",
) -> str:
    """Generate response using OpenAI with retrieved context.

    Args:
        openai_key: API key.
        user_message: The latest user turn.
        context: Pre-formatted retrieval context (may be empty).
        conversation_history: List of {"role", "content"} dicts of previous turns.
        model: Chat-completion model name.

    Returns:
        The assistant's reply as a string.
    """
    # 1. System prompt positioning the model as a NASA expert.
    messages: List[Dict] = [{"role": "system", "content": NASA_SYSTEM_PROMPT}]

    # 2. Retrieved-context block (passed as a second system message so it is
    #    clearly separated from the persona and easy for the model to ground on).
    if context:
        messages.append({
            "role": "system",
            "content": (
                "Use the following retrieved mission documents as your source "
                "of truth for this question:\n\n" + context
            ),
        })
    else:
        messages.append({
            "role": "system",
            "content": (
                "No mission-document context was retrieved for this question. "
                "If the question cannot be answered from general NASA knowledge "
                "alone, say that the archive did not return matching documents."
            ),
        })

    # 3. Recent chat history (keep the last 8 turns so token usage stays bounded).
    history = conversation_history[-8:] if conversation_history else []
    for turn in history:
        role = turn.get("role")
        content = turn.get("content", "")
        if role in {"user", "assistant"} and content:
            messages.append({"role": role, "content": content})

    # 4. Current user question.
    messages.append({"role": "user", "content": user_message})

    # 5. Client construction. Honour OPENAI_BASE_URL so Vocareum's proxy works.
    base_url = os.environ.get("OPENAI_BASE_URL") or None
    client_kwargs = {"api_key": openai_key}
    if base_url:
        client_kwargs["base_url"] = base_url
    client = OpenAI(**client_kwargs)

    # 6. Chat completion. Low temperature for grounded, factual answers.
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0.2,
        max_tokens=800,
    )

    return response.choices[0].message.content or ""
