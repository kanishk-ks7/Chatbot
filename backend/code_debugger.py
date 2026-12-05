"""Code Debugger backend service (Feature 4)."""

import difflib
from dataclasses import dataclass
from typing import Optional

from google import genai

from backend.gemini import GeminiAPIError, generate_ai_response
from backend.prompts import build_code_debugger_prompt, extract_first_code_block
from src.config import LANGUAGE_METADATA


@dataclass(frozen=True)
class DebugResult:
    """Structured result returned by the Code Debugger feature."""

    raw_markdown: str
    corrected_code: str
    diff_text: str
    syntax: str


def _compute_code_diff(original_code: str, corrected_code: str) -> str:
    """Compute a readable unified diff between original and corrected code."""
    if not corrected_code:
        return ""

    original_lines = original_code.strip().splitlines()
    corrected_lines = corrected_code.strip().splitlines()
    if original_lines == corrected_lines:
        return ""

    diff_lines = list(
        difflib.unified_diff(
            original_lines,
            corrected_lines,
            fromfile="original_code",
            tofile="corrected_code",
            lineterm="",
        )
    )
    return "\n".join(diff_lines)


def debug_code(
    code: str,
    language: str = "Python",
    error_description: str = "",
    client: Optional[genai.Client] = None,
) -> DebugResult:
    """Analyze student code for syntax/logical issues and return fixes plus a diff."""
    cleaned_code = (code or "").strip()
    if not cleaned_code:
        raise GeminiAPIError("Please paste the code you want to debug before submitting.")

    prompt = build_code_debugger_prompt(
        code=cleaned_code,
        language=language,
        error_description=error_description,
    )
    raw_markdown = generate_ai_response(user_message=prompt, client=client)

    corrected_code = extract_first_code_block(raw_markdown)
    diff_text = _compute_code_diff(cleaned_code, corrected_code)
    meta = LANGUAGE_METADATA.get(language, {"ext": "txt", "syntax": "text"})

    return DebugResult(
        raw_markdown=raw_markdown,
        corrected_code=corrected_code,
        diff_text=diff_text,
        syntax=meta["syntax"],
    )
