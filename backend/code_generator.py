"""Code Generator backend service (Feature 3)."""

import re
from dataclasses import dataclass
from typing import Optional

from google import genai

from backend.gemini import GeminiAPIError, generate_ai_response
from backend.prompts import build_code_generator_prompt, extract_first_code_block
from src.config import LANGUAGE_METADATA


@dataclass(frozen=True)
class CodeGenerationResult:
    """Structured result returned by the Code Generator feature."""

    raw_markdown: str
    code: str
    language: str
    syntax: str
    filename: str


def _validate_description(description: str) -> str:
    """Ensure the student provided a meaningful program description."""
    cleaned = (description or "").strip()
    words = re.findall(r"[a-zA-Z]{2,}", cleaned)
    if len(cleaned) < 8 or len(words) < 2:
        raise GeminiAPIError(
            "Your program description looks too brief or unclear. "
            "Please describe what the program should do (for example: "
            "'Generate a Python program to check whether a number is prime')."
        )
    return cleaned


def generate_code(
    description: str,
    language: str = "Python",
    client: Optional[genai.Client] = None,
) -> CodeGenerationResult:
    """Generate complete code, explanation, and sample I/O for a student prompt."""
    cleaned_description = _validate_description(description)
    prompt = build_code_generator_prompt(description=cleaned_description, language=language)
    raw_markdown = generate_ai_response(user_message=prompt, client=client)

    extracted_code = extract_first_code_block(raw_markdown)
    meta = LANGUAGE_METADATA.get(language, {"ext": "txt", "syntax": "text"})

    return CodeGenerationResult(
        raw_markdown=raw_markdown,
        code=extracted_code,
        language=language,
        syntax=meta["syntax"],
        filename=f"generated_program.{meta['ext']}",
    )
