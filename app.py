"""Main entry point for the AI Student Assistant Streamlit application (Phase 3)."""

import streamlit as st

from src.config import APP_TITLE, DEFAULT_MODE_KEY
from src.ui.chat import render_chat_interface
from src.ui.features import (
    render_code_debugger_view,
    render_code_generator_view,
    render_concept_explainer_view,
    render_interview_prep_view,
)
from src.ui.sidebar import render_sidebar
from src.ui.styles import inject_custom_styles


def initialize_session_state() -> None:
    """Initialize required Streamlit session state keys on first page load."""
    defaults = {
        "messages": [],
        "active_mode": DEFAULT_MODE_KEY,
        "pending_response": False,
        "last_error": None,
        "qa_language": "Auto-detect",
        "qa_level": "Beginner",
        "concept_result": None,
        "generator_result": None,
        "debugger_result": None,
        "interview_result": None,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def main() -> None:
    """Configure the Streamlit page and dispatch the active learning feature."""
    st.set_page_config(
        page_title=APP_TITLE,
        page_icon="🎓",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    initialize_session_state()
    inject_custom_styles()
    render_sidebar()

    mode_views = {
        "programming_qa": render_chat_interface,
        "concept_explanation": render_concept_explainer_view,
        "code_generator": render_code_generator_view,
        "code_debugger": render_code_debugger_view,
        "interview_prep": render_interview_prep_view,
    }
    active_view = mode_views.get(st.session_state.active_mode, render_chat_interface)
    active_view()


if __name__ == "__main__":
    main()
