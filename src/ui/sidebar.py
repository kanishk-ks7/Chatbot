"""Sidebar navigation and conversation controls for AI Student Assistant."""

import streamlit as st

from src.config import APP_PHASE_LABEL, APP_TITLE, ASSISTANT_MODES


def render_sidebar() -> None:
    """Render the sidebar with New Chat, learning modes, and Clear Conversation."""
    with st.sidebar:
        # Application brand header
        st.markdown(
            f"""
            <div class="sidebar-brand">
                <p class="sidebar-brand-title">🎓 {APP_TITLE}</p>
                <span class="sidebar-brand-badge">{APP_PHASE_LABEL}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Primary action: start a brand-new conversation in Programming Q&A
        if st.button("＋ New Chat", use_container_width=True, type="primary"):
            st.session_state.messages = []
            st.session_state.pending_response = False
            st.session_state.last_error = None
            st.session_state.active_mode = "programming_qa"
            st.rerun()

        # Navigation modes
        st.markdown('<div class="sidebar-section-label">Learning Modes</div>', unsafe_allow_html=True)

        active_mode = st.session_state.active_mode
        for mode in ASSISTANT_MODES:
            is_active = mode.key == active_mode
            button_label = f"{mode.icon}  {mode.label}"
            if st.button(
                button_label,
                key=f"mode_btn_{mode.key}",
                use_container_width=True,
                type="primary" if is_active else "secondary",
            ):
                st.session_state.active_mode = mode.key
                st.rerun()

        st.divider()

        # Conversation management
        has_content = bool(
            st.session_state.messages
            or st.session_state.get("concept_result")
            or st.session_state.get("generator_result")
            or st.session_state.get("debugger_result")
            or st.session_state.get("interview_result")
        )
        if st.button(
            "🗑️ Clear Conversation",
            key="sidebar_clear_chat",
            use_container_width=True,
            disabled=not has_content,
        ):
            st.session_state.messages = []
            st.session_state.pending_response = False
            st.session_state.last_error = None
            st.session_state.concept_result = None
            st.session_state.generator_result = None
            st.session_state.debugger_result = None
            st.session_state.interview_result = None
            st.rerun()

        # Roadmap note for project phases
        st.markdown(
            """
            <div class="sidebar-footer">
                <strong>Roadmap</strong><br>
                • Phase 1: UI layout (Done)<br>
                • Phase 2: Gemini AI (Done)<br>
                • Phase 3: 6 Core AI Features (Active)<br>
                • Phase 4: SQLite persistence
            </div>
            """,
            unsafe_allow_html=True,
        )
