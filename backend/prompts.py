"""Prompt builders and shared text/code helpers for AI Student Assistant (Phase 3)."""

import re
from typing import Optional

from src.config import SYSTEM_INSTRUCTION

_CODE_BLOCK_PATTERN = re.compile(r"```[a-zA-Z0-9_+-]*\s*\n(.*?)```", re.DOTALL)


def extract_first_code_block(markdown_text: str) -> str:
    """Extract the first fenced markdown code block from a Gemini response."""
    match = _CODE_BLOCK_PATTERN.search(markdown_text or "")
    if not match:
        return ""
    return match.group(1).strip()


def build_programming_qa_prompt(
    question: str,
    language: str = "Auto-detect",
    level: str = "Beginner",
    has_history: bool = False,
) -> str:
    """Format a Programming Q&A message with optional language and level context."""
    cleaned = question.strip()
    if has_history:
        # For follow-up turns, keep the student's message natural while noting preferences.
        return (
            f"{cleaned}\n\n"
            f"[Tutor context: Preferred language={language}; Explanation depth={level}. "
            "Use simple English, step-by-step explanations, and formatted code blocks when helpful.]"
        )

    language_note = (
        f"Focus on **{language}**."
        if language and language != "Auto-detect"
        else "Detect the relevant programming language from the question (Python, Java, C, C++, HTML, CSS, or JavaScript)."
    )
    return (
        f"Student Question: {cleaned}\n\n"
        f"Preferences:\n"
        f"- Explanation level: {level}\n"
        f"- Language: {language_note}\n"
        "- Use simple English, step-by-step reasoning, and properly fenced code blocks with practical examples."
    )


def build_concept_explanation_prompt(concept: str, language: str) -> str:
    """Build the structured prompt for Concept Explanation."""
    return (
        f"Explain the programming concept '{concept.strip()}' in **{language}** "
        "for a student using simple, beginner-friendly English.\n\n"
        "Structure your response using these exact markdown headings:\n"
        "## Definition\n"
        "## Explanation\n"
        "## Syntax\n"
        "## Example Program\n"
        "## Line-by-Line Explanation\n"
        "## Advantages\n"
        "## Real-World Application\n\n"
        f"Make sure the Syntax and Example Program use properly fenced `{language.lower()}` code blocks."
    )


def build_code_generator_prompt(description: str, language: str) -> str:
    """Build the structured prompt for Code Generator."""
    return (
        f"Generate a complete, clean, well-commented **{language}** program based on this student request:\n"
        f"\"{description.strip()}\"\n\n"
        "If the request is unclear or impossible to implement as stated, politely explain what is missing "
        "and ask the student to clarify before guessing.\n\n"
        "Otherwise, organize your response using these exact markdown headings:\n"
        "## Program Description\n"
        "## Complete Code\n"
        f"(Provide one complete runnable code block using ```{language.lower()} ... ```)\n"
        "## Explanation\n"
        "## Sample Input\n"
        "## Sample Output"
    )


def build_code_debugger_prompt(
    code: str,
    language: str,
    error_description: Optional[str] = None,
) -> str:
    """Build the structured prompt for Code Debugger (static analysis only)."""
    error_note = (error_description or "").strip() or "No error message provided by the student."
    return (
        f"Inspect the following **{language}** code carefully for syntax errors, runtime risks, and logical bugs.\n\n"
        "IMPORTANT RULE: You are performing static code inspection only. "
        "Do NOT claim that you executed, compiled, or ran the code.\n\n"
        f"Student's error description:\n{error_note}\n\n"
        f"Original {language} code:\n"
        f"```{language.lower()}\n{code.strip()}\n```\n\n"
        "Structure your response using these exact markdown headings:\n"
        "## Error Identification\n"
        "## Error Explanation\n"
        "## Corrected Code\n"
        f"(Provide the full corrected program inside a single ```{language.lower()} ... ``` code block)\n"
        "## Explanation of Corrections\n"
        "## Suggestions to Avoid Similar Mistakes"
    )


def build_interview_prompt(
    subject: str,
    difficulty: str,
    num_questions: int,
    topic_focus: Optional[str] = None,
    include_coding: bool = True,
) -> str:
    """Build the structured prompt for Interview Preparation."""
    focus_note = (
        f"Specific topic focus: {topic_focus.strip()}"
        if topic_focus and topic_focus.strip()
        else "Cover the core topics of this subject, organized under clear topic headings."
    )
    coding_note = (
        "Include practical coding/problem-solving interview questions alongside conceptual ones."
        if include_coding
        else "Focus on conceptual and theoretical technical interview questions."
    )
    return (
        f"Generate **{num_questions}** **{difficulty}**-level technical interview questions for **{subject}**.\n"
        f"{focus_note}\n"
        f"{coding_note}\n\n"
        "Organize the questions by topic using markdown headings (e.g., `## Topic: ...`).\n"
        "For EVERY question, include:\n"
        "- **Interview Question:** Clear question statement\n"
        "- **Answer:** Concise, accurate answer\n"
        "- **Explanation:** Beginner-friendly explanation of why it works\n"
        "- **Example:** Short code block or practical example where applicable\n\n"
        f"System tutor personality reminder:\n{SYSTEM_INSTRUCTION}"
    )
