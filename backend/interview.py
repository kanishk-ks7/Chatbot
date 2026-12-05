"""Interview Preparation backend service (Feature 5)."""

from typing import Optional

from google import genai

from backend.gemini import GeminiAPIError, generate_ai_response
from backend.prompts import build_interview_prompt
from src.config import DIFFICULTY_LEVELS


def generate_interview_questions(
    subject: str = "Python",
    difficulty: str = "Beginner",
    num_questions: int = 10,
    topic_focus: str = "",
    include_coding: bool = True,
    client: Optional[genai.Client] = None,
) -> str:
    """Generate topic-organized technical interview questions with answers and examples."""
    cleaned_subject = (subject or "").strip()
    if not cleaned_subject:
        raise GeminiAPIError("Please select a programming language or technical subject.")

    resolved_difficulty = difficulty if difficulty in DIFFICULTY_LEVELS else "Beginner"
    bounded_count = max(1, min(int(num_questions), 15))

    prompt = build_interview_prompt(
        subject=cleaned_subject,
        difficulty=resolved_difficulty,
        num_questions=bounded_count,
        topic_focus=topic_focus,
        include_coding=include_coding,
    )
    return generate_ai_response(user_message=prompt, client=client)
