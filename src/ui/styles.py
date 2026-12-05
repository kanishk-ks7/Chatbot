"""Custom dark-theme styling for AI Student Assistant.

Keeps styling minimal, responsive, and free of distracting animations.
"""

import streamlit as st

CUSTOM_CSS = """
<style>
/* Global layout and typography */
.stApp {
    background-color: #0B0F17;
    color: #E5E7EB;
}

.block-container {
    max-width: 880px;
    padding-top: 2rem;
    padding-bottom: 6rem;
}

/* Sidebar refinement */
[data-testid="stSidebar"] {
    background-color: #101622;
    border-right: 1px solid #1F2937;
}

[data-testid="stSidebar"] .block-container {
    padding-top: 1.5rem;
    padding-bottom: 1.5rem;
}

.sidebar-brand {
    padding: 0.25rem 0 0.75rem 0;
}

.sidebar-brand-title {
    font-size: 1.15rem;
    font-weight: 700;
    color: #F9FAFB;
    margin: 0;
    letter-spacing: -0.01em;
}

.sidebar-brand-badge {
    display: inline-block;
    margin-top: 0.35rem;
    padding: 0.15rem 0.55rem;
    font-size: 0.72rem;
    font-weight: 600;
    color: #A5B4FC;
    background-color: rgba(99, 102, 241, 0.14);
    border: 1px solid rgba(99, 102, 241, 0.3);
    border-radius: 999px;
}

.sidebar-section-label {
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #9CA3AF;
    margin: 0.75rem 0 0.45rem 0;
}

.sidebar-footer {
    margin-top: 1rem;
    padding: 0.75rem 0.85rem;
    background-color: #0B0F17;
    border: 1px solid #1F2937;
    border-radius: 10px;
    font-size: 0.78rem;
    color: #9CA3AF;
    line-height: 1.45;
}

/* Sidebar buttons: left-aligned and clean */
[data-testid="stSidebar"] button {
    justify-content: flex-start;
    border-radius: 8px;
    font-size: 0.9rem;
    font-weight: 500;
    padding: 0.5rem 0.75rem;
}

/* Top context bar */
.chat-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
    padding: 0.75rem 1rem;
    margin-bottom: 1.25rem;
    background-color: #111827;
    border: 1px solid #1F2937;
    border-radius: 12px;
}

.chat-header-mode {
    font-size: 0.95rem;
    font-weight: 600;
    color: #F3F4F6;
    margin: 0;
}

.chat-header-tagline {
    font-size: 0.82rem;
    color: #9CA3AF;
    margin: 0.15rem 0 0 0;
}

/* Welcome hero card */
.welcome-card {
    padding: 1.75rem 1.75rem 1.5rem 1.75rem;
    margin-bottom: 1.25rem;
    background: linear-gradient(180deg, #131B2E 0%, #111827 100%);
    border: 1px solid #243047;
    border-radius: 16px;
}

.welcome-pill {
    display: inline-block;
    padding: 0.2rem 0.65rem;
    font-size: 0.75rem;
    font-weight: 600;
    color: #93C5FD;
    background-color: rgba(59, 130, 246, 0.12);
    border: 1px solid rgba(59, 130, 246, 0.28);
    border-radius: 999px;
    margin-bottom: 0.85rem;
}

.welcome-title {
    font-size: 1.75rem;
    font-weight: 700;
    color: #F9FAFB;
    margin: 0 0 0.5rem 0;
    letter-spacing: -0.02em;
}

.welcome-subtitle {
    font-size: 0.98rem;
    color: #CBD5E1;
    line-height: 1.6;
    margin: 0 0 1.15rem 0;
}

.welcome-capabilities {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(175px, 1fr));
    gap: 0.65rem;
}

.capability-item {
    padding: 0.7rem 0.85rem;
    background-color: rgba(11, 15, 23, 0.7);
    border: 1px solid #1F2937;
    border-radius: 10px;
    font-size: 0.83rem;
    color: #D1D5DB;
    line-height: 1.4;
}

.capability-item strong {
    display: block;
    color: #F9FAFB;
    margin-bottom: 0.15rem;
}

.starter-heading {
    font-size: 0.82rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #9CA3AF;
    margin: 0.5rem 0 0.65rem 0;
}

/* Distinct chat bubbles for student and assistant messages */
[data-testid="stChatMessage"] {
    padding: 1rem 1.15rem;
    border-radius: 14px;
    margin-bottom: 0.85rem;
    border: 1px solid #1F2937;
    background-color: #111827;
}

/* Student bubble: subtle indigo tint and right-aligned feel via accent border */
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
    background-color: #161F33;
    border-color: #2B3A5E;
    border-left: 3px solid #6366F1;
}

/* Assistant bubble: clean dark surface with subtle teal/cyan accent */
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) {
    background-color: #111827;
    border-color: #1F2937;
    border-left: 3px solid #14B8A6;
}

.message-meta {
    font-size: 0.74rem;
    font-weight: 600;
    letter-spacing: 0.03em;
    color: #9CA3AF;
    margin-bottom: 0.35rem;
}

/* Specialized feature panels and monospace code inputs */
.feature-panel {
    padding: 1.1rem 1.25rem;
    margin-top: 0.75rem;
    margin-bottom: 1rem;
    background-color: #111827;
    border: 1px solid #1F2937;
    border-radius: 12px;
}

.stTextArea textarea {
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 0.88rem;
    line-height: 1.5;
}

/* Responsive adjustments for smaller screens */
@media (max-width: 640px) {
    .block-container {
        padding-top: 1rem;
        padding-left: 0.85rem;
        padding-right: 0.85rem;
    }

    .welcome-card {
        padding: 1.25rem;
    }

    .welcome-title {
        font-size: 1.4rem;
    }

    .chat-header {
        flex-direction: column;
        align-items: flex-start;
    }
}
</style>
"""


def inject_custom_styles() -> None:
    """Inject the application's dark-theme CSS into the Streamlit page."""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
