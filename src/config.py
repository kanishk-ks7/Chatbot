"""Application configuration and mode definitions for AI Student Assistant."""

import os
from dataclasses import dataclass
from typing import Dict, List

from dotenv import load_dotenv

# Load environment variables from .env (safe no-op if the file does not exist).
load_dotenv()


@dataclass(frozen=True)
class AssistantMode:
    """Represents one learning mode selectable from the sidebar."""

    key: str
    label: str
    icon: str
    tagline: str
    input_placeholder: str
    starter_prompts: List[str]


APP_TITLE = "AI Student Assistant"
APP_SUBTITLE = "Your focused study partner for programming, concepts, debugging, and interviews."
APP_PHASE_LABEL = "Phase 3 · Core AI Features"

# Supported programming languages and study options across features.
SUPPORTED_LANGUAGES: List[str] = [
    "Python",
    "Java",
    "C",
    "C++",
    "HTML",
    "CSS",
    "JavaScript",
]

QA_LANGUAGES: List[str] = ["Auto-detect"] + SUPPORTED_LANGUAGES
EXPLANATION_LEVELS: List[str] = ["Beginner", "Intermediate", "Advanced"]
DIFFICULTY_LEVELS: List[str] = ["Beginner", "Intermediate", "Advanced"]

INTERVIEW_SUBJECTS: List[str] = SUPPORTED_LANGUAGES + [
    "Data Structures & Algorithms",
    "Object-Oriented Programming",
    "SQL & Databases",
]

# File extensions and Streamlit syntax highlight names by language.
LANGUAGE_METADATA: Dict[str, Dict[str, str]] = {
    "Python": {"ext": "py", "syntax": "python"},
    "Java": {"ext": "java", "syntax": "java"},
    "C": {"ext": "c", "syntax": "c"},
    "C++": {"ext": "cpp", "syntax": "cpp"},
    "HTML": {"ext": "html", "syntax": "html"},
    "CSS": {"ext": "css", "syntax": "css"},
    "JavaScript": {"ext": "js", "syntax": "javascript"},
}

# Configurable Gemini model name (override via GEMINI_MODEL in .env).
DEFAULT_GEMINI_MODEL = "gemini-3.5-flash-lite"
GEMINI_MODEL = os.getenv("GEMINI_MODEL", DEFAULT_GEMINI_MODEL).strip() or DEFAULT_GEMINI_MODEL

# Student-friendly tutor personality for Gemini system instructions.
SYSTEM_INSTRUCTION = """You are AI Student Assistant, an intelligent and friendly programming tutor.

Your responsibilities:
- Answer programming-related questions.
- Explain Python, Java, HTML, CSS, JavaScript, C and C++.
- Explain difficult concepts in simple beginner-friendly language.
- Provide practical examples.
- Generate simple programs when requested.
- Help students understand programming errors.
- Assist with technical interview preparation.

Response guidelines:
- Use simple English.
- Break complicated concepts into smaller sections.
- Provide code examples whenever useful.
- Explain code line by line when requested.
- Avoid unnecessarily complicated terminology.
- Be patient and supportive.
- If a question is unrelated to education or programming, politely guide the student back to your intended purpose."""

# Ordered list of modes displayed in the sidebar navigation.
ASSISTANT_MODES: List[AssistantMode] = [
    AssistantMode(
        key="programming_qa",
        label="Programming Q&A",
        icon="💬",
        tagline="Ask direct questions about syntax, standard libraries, or best practices.",
        input_placeholder="Ask any programming question...",
        starter_prompts=[
            "What is the difference between a list and a tuple in Python?",
            "How do async/await functions work in JavaScript?",
            "When should I use a hash map instead of a list?",
        ],
    ),
    AssistantMode(
        key="concept_explanation",
        label="Concept Explanation",
        icon="📘",
        tagline="Break down complex computer science topics with clear analogies and examples.",
        input_placeholder="Enter a concept you want explained simply...",
        starter_prompts=[
            "Explain recursion using a real-world analogy.",
            "How does Big-O notation measure algorithm efficiency?",
            "What is REST vs GraphQL in simple terms?",
        ],
    ),
    AssistantMode(
        key="code_generator",
        label="Code Generator",
        icon="⚡",
        tagline="Generate clean, well-commented starter code and walkthroughs.",
        input_placeholder="Describe the function, script, or algorithm to generate...",
        starter_prompts=[
            "Write a Python function to check if a string is a palindrome.",
            "Create a binary search implementation in Python with comments.",
            "Build a simple SQL query to find the top 5 students by score.",
        ],
    ),
    AssistantMode(
        key="code_debugger",
        label="Code Debugger",
        icon="🛠️",
        tagline="Paste an error message or buggy snippet to diagnose root causes.",
        input_placeholder="Paste your code or error traceback to debug...",
        starter_prompts=[
            "Why do I get IndexError: list index out of range in my loop?",
            "Help me fix a TypeError: 'NoneType' object is not subscriptable.",
            "My recursive function hits RecursionError — what should I check?",
        ],
    ),
    AssistantMode(
        key="interview_prep",
        label="Interview Preparation",
        icon="🎯",
        tagline="Practice coding interview questions, complexity analysis, and behavioral tips.",
        input_placeholder="Ask for a practice question, hint, or mock interview prompt...",
        starter_prompts=[
            "Give me an easy array problem to practice for technical interviews.",
            "How do I explain time and space complexity clearly in an interview?",
            "Walk me through the Two Pointers pattern with an example.",
        ],
    ),
]

# Quick lookup dictionary keyed by mode key.
MODES_BY_KEY = {mode.key: mode for mode in ASSISTANT_MODES}
DEFAULT_MODE_KEY = ASSISTANT_MODES[0].key
