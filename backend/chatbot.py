"""Programming Q&A and continuous conversation service (Features 1 & 6)."""

from typing import Dict, List, Optional, Sequence

from google import genai

from backend.gemini import GeminiAPIError, generate_ai_response
from backend.prompts import build_programming_qa_prompt


def append_unique_message(
    messages: List[Dict[str, str]],
    role: str,
    content: str,
    mode_label: str = "Programming Q&A",
) -> bool:
    """Append a message to session history only if it does not duplicate the previous entry.

    Returns:
        True if the message was appended, False if skipped as empty or duplicate.
    """
    cleaned = (content or "").strip()
    if not cleaned:
        return False

    if messages:
        last = messages[-1]
        if last.get("role") == role and (last.get("content") or "").strip() == cleaned:
            return False

    messages.append(
        {
            "role": role,
            "content": cleaned,
            "mode_label": mode_label,
        }
    )
    return True


def answer_programming_question(
    question: str,
    chat_history: Optional[Sequence[Dict[str, str]]] = None,
    language: str = "Auto-detect",
    level: str = "Beginner",
    client: Optional[genai.Client] = None,
) -> str:
    """Answer a student's programming question using conversation context.

    Supports Python, Java, C, C++, HTML, CSS, JavaScript, and multi-turn follow-ups
    such as 'Explain that again' or 'Give another example'.
    """
    cleaned = (question or "").strip()
    if not cleaned:
        raise GeminiAPIError("Please enter a programming question before sending.")

    has_history = bool(chat_history)
    formatted_prompt = build_programming_qa_prompt(
        question=cleaned,
        language=language,
        level=level,
        has_history=has_history,
    )

    return generate_ai_response(
        user_message=formatted_prompt,
        chat_history=chat_history,
        client=client,
    )
