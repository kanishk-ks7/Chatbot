"""Dedicated UI views for Concept Explanation, Code Generator, Debugger, and Interview Prep."""

import json
from typing import Any, Callable

import streamlit as st

from backend.chatbot import append_unique_message
from backend.code_debugger import DebugResult, debug_code
from backend.code_generator import CodeGenerationResult, generate_code
from backend.concept_explainer import explain_concept
from backend.gemini import GeminiError
from backend.interview import generate_interview_questions
from src.config import DIFFICULTY_LEVELS, INTERVIEW_SUBJECTS, SUPPORTED_LANGUAGES
from src.ui.chat import render_mode_header


def _run_with_spinner(spinner_text: str, fn: Callable[[], Any]) -> Any:
    """Execute a backend Gemini call with a loading spinner and friendly error reporting."""
    try:
        with st.spinner(spinner_text):
            return fn()
    except GeminiError as exc:
        st.error(str(exc))
        return None


def _render_copy_button(code_text: str, label: str = "📋 Copy Code") -> None:
    """Render a dark-themed client-side Copy Code button using the Clipboard API."""
    encoded = json.dumps(code_text)
    st.iframe(
        f"""
        <div style="margin: 0;">
            <button id="copy-btn" style="
                width: 100%;
                padding: 0.5rem 0.75rem;
                background-color: #1F2937;
                color: #E5E7EB;
                border: 1px solid #374151;
                border-radius: 8px;
                font-family: sans-serif;
                font-size: 0.875rem;
                font-weight: 500;
                cursor: pointer;
            ">{label}</button>
        </div>
        <script>
            const btn = document.getElementById("copy-btn");
            const text = {encoded};
            btn.addEventListener("click", async () => {{
                try {{
                    await navigator.clipboard.writeText(text);
                    btn.innerText = "✓ Copied!";
                    setTimeout(() => {{ btn.innerText = "{label}"; }}, 1800);
                }} catch (err) {{
                    btn.innerText = "Copy via code block ↗";
                }}
            }});
        </script>
        """,
        height=44,
    )


def _send_to_followup_chat(user_summary: str, assistant_content: str, mode_label: str) -> None:
    """Seed a feature output into Continuous Conversation and switch to Programming Q&A."""
    append_unique_message(
        st.session_state.messages,
        role="user",
        content=user_summary,
        mode_label=mode_label,
    )
    append_unique_message(
        st.session_state.messages,
        role="assistant",
        content=assistant_content,
        mode_label=mode_label,
    )
    st.session_state.pending_response = False
    st.session_state.last_error = None
    st.session_state.active_mode = "programming_qa"
    st.rerun()


def render_concept_explainer_view() -> None:
    """Render the dedicated Concept Explanation workspace (Feature 2)."""
    render_mode_header("concept_explanation", clear_key="concept_header_clear")

    with st.form("concept_explainer_form"):
        col_concept, col_lang = st.columns([3, 1.4])
        with col_concept:
            concept = st.text_input(
                "Programming Concept",
                placeholder="e.g., Inheritance, Polymorphism, Recursion, Pointers",
                key="concept_input",
            )
        with col_lang:
            language = st.selectbox(
                "Programming Language",
                SUPPORTED_LANGUAGES,
                index=SUPPORTED_LANGUAGES.index("Java"),
                key="concept_language",
            )

        submitted = st.form_submit_button("Explain Concept", type="primary", use_container_width=True)

    if submitted:
        result = _run_with_spinner(
            "Generating concept explanation...",
            lambda: explain_concept(concept=concept, language=language),
        )
        if result:
            st.session_state.concept_result = {
                "concept": concept.strip(),
                "language": language,
                "content": result,
            }

    saved = st.session_state.get("concept_result")
    if saved:
        st.subheader(f"{saved['concept']} ({saved['language']})")
        st.markdown(saved["content"])
        if st.button("Ask Follow-up in Q&A Chat", key="concept_followup_btn"):
            _send_to_followup_chat(
                user_summary=f"Explain {saved['concept']} in {saved['language']}.",
                assistant_content=saved["content"],
                mode_label="Concept Explanation",
            )


def render_code_generator_view() -> None:
    """Render the dedicated Code Generator workspace (Feature 3)."""
    render_mode_header("code_generator", clear_key="generator_header_clear")

    with st.form("code_generator_form"):
        language = st.selectbox(
            "Programming Language",
            SUPPORTED_LANGUAGES,
            index=0,
            key="generator_language",
        )
        description = st.text_area(
            "Program Description",
            placeholder="Describe what you want the program to do (e.g., Generate a Python program to find factorial of a number).",
            height=120,
            key="generator_description",
        )
        submitted = st.form_submit_button("Generate Code", type="primary", use_container_width=True)

    if submitted:
        result = _run_with_spinner(
            "Generating code and explanation...",
            lambda: generate_code(description=description, language=language),
        )
        if result:
            st.session_state.generator_result = result

    saved: CodeGenerationResult | None = st.session_state.get("generator_result")
    if saved:
        if saved.code:
            st.markdown("### Generated Code")
            st.code(saved.code, language=saved.syntax)

            col_copy, col_dl, col_chat = st.columns([1.2, 1.3, 1.7])
            with col_copy:
                _render_copy_button(saved.code)
            with col_dl:
                st.download_button(
                    "⬇️ Download Code",
                    data=saved.code,
                    file_name=saved.filename,
                    mime="text/plain",
                    use_container_width=True,
                )
            with col_chat:
                if st.button("Explain in Q&A Chat", key="generator_followup_btn", use_container_width=True):
                    _send_to_followup_chat(
                        user_summary=f"Generate {saved.language} code: {st.session_state.get('generator_description', '').strip() or saved.filename}",
                        assistant_content=saved.raw_markdown,
                        mode_label="Code Generator",
                    )

        st.markdown("### Full Breakdown")
        st.markdown(saved.raw_markdown)


def render_code_debugger_view() -> None:
    """Render the dedicated Code Debugger workspace (Feature 4)."""
    render_mode_header("code_debugger", clear_key="debugger_header_clear")

    with st.form("code_debugger_form"):
        col_lang, col_err = st.columns([1.4, 3])
        with col_lang:
            language = st.selectbox(
                "Programming Language",
                SUPPORTED_LANGUAGES,
                index=0,
                key="debugger_language",
            )
        with col_err:
            error_description = st.text_input(
                "Error Description or Traceback (Optional)",
                placeholder="e.g., SyntaxError: expected ':' or unexpected output",
                key="debugger_error_note",
            )

        code_input = st.text_area(
            "Paste Your Code",
            placeholder="Paste the code you want to inspect and debug...",
            height=200,
            key="debugger_code_input",
        )
        submitted = st.form_submit_button("Debug Code", type="primary", use_container_width=True)

    if submitted:
        result = _run_with_spinner(
            "Inspecting code for errors...",
            lambda: debug_code(
                code=code_input,
                language=language,
                error_description=error_description,
            ),
        )
        if result:
            st.session_state.debugger_result = result

    saved: DebugResult | None = st.session_state.get("debugger_result")
    if saved:
        st.info("Static inspection only — code was not executed or run.")
        st.markdown(saved.raw_markdown)

        if saved.diff_text:
            st.markdown("### Code Difference (Original vs. Corrected)")
            st.code(saved.diff_text, language="diff")

        if saved.corrected_code:
            col_copy, col_dl = st.columns([1, 1])
            with col_copy:
                _render_copy_button(saved.corrected_code, label="📋 Copy Corrected Code")
            with col_dl:
                ext = "py" if saved.syntax == "python" else saved.syntax
                st.download_button(
                    "⬇️ Download Corrected Code",
                    data=saved.corrected_code,
                    file_name=f"corrected_code.{ext}",
                    mime="text/plain",
                    use_container_width=True,
                )


def render_interview_prep_view() -> None:
    """Render the dedicated Interview Preparation workspace (Feature 5)."""
    render_mode_header("interview_prep", clear_key="interview_header_clear")

    with st.form("interview_prep_form"):
        col_sub, col_diff, col_num = st.columns([2, 1.3, 1.1])
        with col_sub:
            subject = st.selectbox(
                "Language or Technical Subject",
                INTERVIEW_SUBJECTS,
                index=0,
                key="interview_subject",
            )
        with col_diff:
            difficulty = st.selectbox(
                "Difficulty Level",
                DIFFICULTY_LEVELS,
                index=0,
                key="interview_difficulty",
            )
        with col_num:
            num_questions = st.number_input(
                "Questions",
                min_value=1,
                max_value=15,
                value=10,
                step=1,
                key="interview_num_questions",
            )

        topic_focus = st.text_input(
            "Specific Topic Focus (Optional)",
            placeholder="e.g., OOP, Lists & Dictionaries, Recursion, Two Pointers",
            key="interview_topic_focus",
        )
        include_coding = st.checkbox(
            "Include coding interview questions",
            value=True,
            key="interview_include_coding",
        )
        submitted = st.form_submit_button(
            "Generate Interview Questions",
            type="primary",
            use_container_width=True,
        )

    if submitted:
        result = _run_with_spinner(
            "Generating interview questions and answers...",
            lambda: generate_interview_questions(
                subject=subject,
                difficulty=difficulty,
                num_questions=int(num_questions),
                topic_focus=topic_focus,
                include_coding=include_coding,
            ),
        )
        if result:
            st.session_state.interview_result = {
                "subject": subject,
                "difficulty": difficulty,
                "count": int(num_questions),
                "content": result,
            }

    saved = st.session_state.get("interview_result")
    if saved:
        st.subheader(f"{saved['subject']} · {saved['difficulty']} ({saved['count']} Questions)")
        st.markdown(saved["content"])
        st.download_button(
            "⬇️ Download Study Sheet (.md)",
            data=saved["content"],
            file_name=f"interview_{saved['subject'].lower().replace(' ', '_')}_{saved['difficulty'].lower()}.md",
            mime="text/markdown",
        )
