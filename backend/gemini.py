"""Google Gemini API backend for AI Student Assistant (Phase 2)."""

import os
from typing import Dict, List, Optional, Sequence

from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

from src.config import DEFAULT_GEMINI_MODEL, SYSTEM_INSTRUCTION

# Placeholder values that should be treated as an unconfigured API key.
_PLACEHOLDER_KEYS = {
    "",
    "your_gemini_api_key_here",
    "your-api-key-here",
    "YOUR_GEMINI_API_KEY",
}


class GeminiError(Exception):
    """Base exception for Gemini backend errors shown to the user."""


class MissingAPIKeyError(GeminiError):
    """Raised when GEMINI_API_KEY is missing or still set to a placeholder."""


class GeminiAPIError(GeminiError):
    """Raised when a Gemini API call fails or returns an invalid response."""


def load_api_key() -> str:
    """Load the Gemini API key from environment variables or the .env file.

    Returns:
        The non-empty Gemini API key string.

    Raises:
        MissingAPIKeyError: If GEMINI_API_KEY is missing or still a placeholder.
    """
    current_key = os.getenv("GEMINI_API_KEY", "").strip()
    if current_key in _PLACEHOLDER_KEYS:
        # Re-read .env in case the user added their key after app startup.
        load_dotenv(override=True)
        current_key = os.getenv("GEMINI_API_KEY", "").strip()

    if current_key in _PLACEHOLDER_KEYS:
        raise MissingAPIKeyError(
            "Gemini API key is missing. Please add `GEMINI_API_KEY=your_actual_key` "
            "to the `.env` file in the project root and try again."
        )

    return current_key


def get_model_name() -> str:
    """Return the configured Gemini model name from environment or defaults."""
    load_dotenv(override=True)
    model_name = os.getenv("GEMINI_MODEL", DEFAULT_GEMINI_MODEL).strip()
    return model_name or DEFAULT_GEMINI_MODEL


def initialize_gemini_client(api_key: Optional[str] = None) -> genai.Client:
    """Initialize and return an authenticated Google Gen AI client.

    Args:
        api_key: Optional explicit API key; if omitted, loads from .env/environment.

    Returns:
        A configured ``google.genai.Client`` instance.
    """
    resolved_key = api_key.strip() if api_key else load_api_key()
    if resolved_key in _PLACEHOLDER_KEYS:
        raise MissingAPIKeyError(
            "Gemini API key is missing. Please add `GEMINI_API_KEY` to your `.env` file."
        )

    try:
        return genai.Client(api_key=resolved_key)
    except Exception as exc:  # pragma: no cover - defensive guard
        raise GeminiAPIError(
            "Could not initialize the Gemini client. Please check your configuration."
        ) from exc


def _build_contents(
    user_message: str,
    chat_history: Optional[Sequence[Dict[str, str]]] = None,
) -> List[types.Content]:
    """Convert chat history and the current prompt into Gemini Content objects."""
    contents: List[types.Content] = []

    if chat_history:
        for message in chat_history:
            text = (message.get("content") or "").strip()
            if not text:
                continue
            role = "user" if message.get("role") == "user" else "model"
            contents.append(
                types.Content(
                    role=role,
                    parts=[types.Part.from_text(text=text)],
                )
            )

    contents.append(
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=user_message.strip())],
        )
    )
    return contents


def _format_api_error(exc: errors.APIError) -> str:
    """Translate a google-genai APIError into a friendly message for students."""
    raw_message = str(getattr(exc, "message", None) or exc)
    lower_msg = raw_message.lower()
    code = getattr(exc, "code", None)
    status = str(getattr(exc, "status", "") or "").upper()

    if (
        code in (401, 403)
        or status in {"UNAUTHENTICATED", "PERMISSION_DENIED"}
        or "api key" in lower_msg
        or "api_key_invalid" in lower_msg
    ):
        return (
            "Your Gemini API key appears to be invalid or lacks permission. "
            "Please double-check `GEMINI_API_KEY` in your `.env` file."
        )

    if code == 429 or status == "RESOURCE_EXHAUSTED" or "quota" in lower_msg or "rate" in lower_msg:
        return (
            "The Gemini API rate limit or quota was reached. "
            "Please wait a moment and try sending your question again."
        )

    if code == 404 or status == "NOT_FOUND":
        return (
            f"The configured Gemini model (`{get_model_name()}`) was not found. "
            "Please verify `GEMINI_MODEL` in your `.env` file or `src/config.py`."
        )

    return (
        "Something went wrong while contacting the Gemini API. "
        "Please try again in a moment."
    )


def generate_ai_response(
    user_message: str,
    chat_history: Optional[Sequence[Dict[str, str]]] = None,
    client: Optional[genai.Client] = None,
    model_name: Optional[str] = None,
    system_instruction: Optional[str] = None,
) -> str:
    """Send a student's message (with optional history) to Gemini and return the reply.

    Args:
        user_message: The latest prompt submitted by the student.
        chat_history: Prior conversation turns so follow-up questions have context.
        client: Optional pre-initialized Gemini client (useful for testing).
        model_name: Optional model override; defaults to ``get_model_name()``.
        system_instruction: Optional override for the system instruction prompt.

    Returns:
        The assistant's generated text response.

    Raises:
        MissingAPIKeyError: If the Gemini API key is not configured.
        GeminiAPIError: If the request fails or returns no text.
    """
    cleaned_message = (user_message or "").strip()
    if not cleaned_message:
        raise GeminiAPIError("Please enter a question or message before sending.")

    active_client = client or initialize_gemini_client()
    active_model = model_name or get_model_name()
    active_instruction = (system_instruction or SYSTEM_INSTRUCTION).strip()
    contents = _build_contents(cleaned_message, chat_history)

    try:
        response = active_client.models.generate_content(
            model=active_model,
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=active_instruction,
            ),
        )
    except MissingAPIKeyError:
        raise
    except errors.APIError as exc:
        raise GeminiAPIError(_format_api_error(exc)) from exc
    except (ConnectionError, TimeoutError, OSError) as exc:
        raise GeminiAPIError(
            "Unable to reach the Gemini service. Please check your internet connection and try again."
        ) from exc
    except Exception as exc:
        raise GeminiAPIError(
            "An unexpected error occurred while generating the response. Please try again."
        ) from exc

    response_text = (getattr(response, "text", None) or "").strip()
    if not response_text:
        raise GeminiAPIError(
            "Gemini returned an empty response. Please try rephrasing your question."
        )

    return response_text
