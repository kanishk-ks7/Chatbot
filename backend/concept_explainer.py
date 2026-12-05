"""Concept Explanation backend service (Feature 2)."""

from typing import Optional

from google import genai

from backend.gemini import GeminiAPIError, generate_ai_response
from backend.prompts import build_concept_explanation_prompt


def explain_concept(
    concept: str,
    language: str = "Python",
    client: Optional[genai.Client] = None,
) -> str:
    """Generate a structured, beginner-friendly concept explanation for a language."""
    cleaned_concept = (concept or "").strip()
    if len(cleaned_concept) < 2:
        raise GeminiAPIError(
            "Please enter a valid programming concept (for example: Inheritance, Recursion, or Pointers)."
        )

    prompt = build_concept_explanation_prompt(concept=cleaned_concept, language=language)
    return generate_ai_response(user_message=prompt, client=client)
