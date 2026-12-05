"""Main chat view: header, welcome screen, chat bubbles, and chat input."""

from html import escape

import streamlit as st

from src.config import (
    APP_SUBTITLE,
    APP_TITLE,
    EXPLANATION_LEVELS,
    MODES_BY_KEY,
    QA_LANGUAGES,
)
from backend.chatbot import answer_programming_question, append_unique_message
from backend.gemini import GeminiError


def _queue_user_message(user_text: str, mode_key: str) -> None:
    """Append the student's message safely (preventing duplicates) and mark reply pending."""
    if st.session_state.get("pending_response"):
        return

    mode = MODES_BY_KEY[mode_key]
    appended = append_unique_message(
        st.session_state.messages,
        role="user",
        content=user_text,
        mode_label=mode.label,
    )
    if appended:
        st.session_state.last_error = None
        st.session_state.pending_response = True


def render_mode_header(mode_key: str, clear_key: str = "header_clear_chat") -> None:
    """Render a compact context bar showing the active mode and quick clear action."""
    mode = MODES_BY_KEY[mode_key]
    col_info, col_action = st.columns([5, 1.4], vertical_alignment="center")

    with col_info:
        st.markdown(
            f"""
            <div class="chat-header">
                <div>
                    <p class="chat-header-mode">{escape(mode.icon)} {escape(mode.label)}</p>
                    <p class="chat-header-tagline">{escape(mode.tagline)}</p>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_action:
        if mode_key == "programming_qa":
            disabled = len(st.session_state.messages) == 0
            label = "Clear Chat"
        else:
            result_key = {
                "concept_explanation": "concept_result",
                "code_generator": "generator_result",
                "code_debugger": "debugger_result",
                "interview_prep": "interview_result",
            }.get(mode_key, "")
            disabled = not bool(st.session_state.get(result_key))
            label = "Clear Output"

        if st.button(
            label,
            key=clear_key,
            use_container_width=True,
            disabled=disabled,
        ):
            if mode_key == "programming_qa":
                st.session_state.messages = []
                st.session_state.pending_response = False
                st.session_state.last_error = None
            elif result_key:
                st.session_state[result_key] = None
            st.rerun()


def _render_welcome_screen(mode_key: str) -> None:
    """Render the welcome screen introducing AI Student Assistant and starter prompts."""
    mode = MODES_BY_KEY[mode_key]

    st.markdown(
        f"""
        <div class="welcome-card">
            <span class="welcome-pill">Welcome · {escape(mode.icon)} {escape(mode.label)}</span>
            <h1 class="welcome-title">{escape(APP_TITLE)}</h1>
            <p class="welcome-subtitle">{escape(APP_SUBTITLE)}</p>
            <div class="welcome-capabilities">
                <div class="capability-item">
                    <strong>💬 Programming Q&amp;A</strong>
                    Get clear answers on syntax, libraries, and best practices.
                </div>
                <div class="capability-item">
                    <strong>📘 Concept Explanation</strong>
                    Learn CS fundamentals with intuitive analogies.
                </div>
                <div class="capability-item">
                    <strong>⚡ Code &amp; Debugging</strong>
                    Generate starter snippets or diagnose tricky errors.
                </div>
                <div class="capability-item">
                    <strong>🎯 Interview Prep</strong>
                    Practice problem patterns and complexity analysis.
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        f'<div class="starter-heading">Try a {escape(mode.label)} prompt</div>',
        unsafe_allow_html=True,
    )

    # Render clickable starter prompt cards in a responsive row
    cols = st.columns(len(mode.starter_prompts))
    for idx, prompt in enumerate(mode.starter_prompts):
        with cols[idx]:
            if st.button(prompt, key=f"starter_{mode.key}_{idx}", use_container_width=True):
                _queue_user_message(prompt, mode.key)
                st.rerun()


def _render_chat_history() -> None:
    """Render all messages in separate styled chat bubbles."""
    for message in st.session_state.messages:
        is_user = message["role"] == "user"
        avatar = "🧑‍🎓" if is_user else "🤖"
        speaker = "Student" if is_user else f"AI Student Assistant · {message.get('mode_label', '')}"

        with st.chat_message(message["role"], avatar=avatar):
            st.markdown(f'<div class="message-meta">{escape(speaker)}</div>', unsafe_allow_html=True)
            st.markdown(message["content"])


def _generate_pending_reply(mode_key: str) -> None:
    """Call Gemini for the pending student message while showing a loading spinner."""
    if not st.session_state.get("pending_response") or not st.session_state.messages:
        return

    latest_message = st.session_state.messages[-1]
    if latest_message.get("role") != "user":
        st.session_state.pending_response = False
        return

    mode = MODES_BY_KEY[mode_key]
    prior_history = st.session_state.messages[:-1]

    with st.chat_message("assistant", avatar="🤖"):
        st.markdown(
            f'<div class="message-meta">{escape(f"AI Student Assistant · {mode.label}")}</div>',
            unsafe_allow_html=True,
        )
        with st.spinner("Thinking..."):
            try:
                reply = answer_programming_question(
                    question=latest_message["content"],
                    chat_history=prior_history,
                    language=st.session_state.get("qa_language", "Auto-detect"),
                    level=st.session_state.get("qa_level", "Beginner"),
                )
            except GeminiError as exc:
                st.session_state.last_error = str(exc)
                st.session_state.pending_response = False
                st.rerun()
            else:
                append_unique_message(
                    st.session_state.messages,
                    role="assistant",
                    content=reply,
                    mode_label=mode.label,
                )
                st.session_state.last_error = None
                st.session_state.pending_response = False
                st.rerun()


def render_chat_interface() -> None:
    """Render the Programming Q&A and Continuous Conversation workspace."""
    mode_key = "programming_qa"
    mode = MODES_BY_KEY[mode_key]

    render_mode_header(mode_key)

    col_lang, col_level = st.columns(2)
    with col_lang:
        st.selectbox("Language Focus", QA_LANGUAGES, key="qa_language")
    with col_level:
        st.selectbox("Explanation Depth", EXPLANATION_LEVELS, key="qa_level")

    if not st.session_state.messages:
        _render_welcome_screen(mode_key)
    else:
        _render_chat_history()
        _generate_pending_reply(mode_key)

    if st.session_state.get("last_error"):
        st.error(st.session_state.last_error)

    # Streamlit's chat_input renders an input field paired with a built-in send button.
    user_prompt = st.chat_input(mode.input_placeholder)
    if user_prompt:
        _queue_user_message(user_prompt, mode_key)
        st.rerun()
