"""Placeholder response generator for Phase 1.

In Phase 2, this module will be replaced or backed by the Gemini API service
while keeping the same function signature so the UI code stays unchanged.
"""

from src.config import DEFAULT_MODE_KEY, MODES_BY_KEY


def generate_placeholder_response(user_message: str, mode_key: str) -> str:
    """Return a structured, mode-aware placeholder response for Phase 1 testing.

    Args:
        user_message: The prompt or question submitted by the student.
        mode_key: Key of the currently selected assistant mode.

    Returns:
        A markdown-formatted placeholder assistant response.
    """
    mode = MODES_BY_KEY.get(mode_key, MODES_BY_KEY[DEFAULT_MODE_KEY])
    snippet = user_message.strip()
    preview = snippet if len(snippet) <= 120 else f"{snippet[:117]}..."

    if mode.key == "programming_qa":
        return (
            f"**{mode.icon} {mode.label}**\n\n"
            f"You asked: *\"{preview}\"*\n\n"
            "Here is how I would structure the answer:\n"
            "- **Direct Answer:** Concise summary addressing your exact question.\n"
            "- **Key Details:** Important rules, edge cases, and language nuances.\n"
            "- **Quick Example:** A minimal snippet showing the concept in action.\n\n"
            "---\n"
            "*Phase 1 placeholder response — live Gemini API answers will be enabled in Phase 2.*"
        )

    if mode.key == "concept_explanation":
        return (
            f"**{mode.icon} {mode.label}**\n\n"
            f"Topic requested: *\"{preview}\"*\n\n"
            "A beginner-friendly breakdown will cover:\n"
            "1. **Intuition First:** A simple real-world analogy before formal terms.\n"
            "2. **How It Works:** Step-by-step mental model of what happens under the hood.\n"
            "3. **Code Example:** A short annotated example to connect theory to practice.\n"
            "4. **Common Pitfalls:** Mistakes students often run into.\n\n"
            "---\n"
            "*Phase 1 placeholder response — live Gemini API explanations will be enabled in Phase 2.*"
        )

    if mode.key == "code_generator":
        return (
            f"**{mode.icon} {mode.label}**\n\n"
            f"Code request: *\"{preview}\"*\n\n"
            "```python\n"
            "def example_solution(data):\n"
            "    \"\"\"Placeholder generated code for Phase 1 UI preview.\"\"\"\n"
            "    # Step 1: Validate inputs\n"
            "    if not data:\n"
            "        return None\n"
            "    # Step 2: Process and return result\n"
            "    return data\n"
            "```\n\n"
            "**What Phase 2 will add:** Tailored production-clean code in your requested language, "
            "line-by-line explanation, and time/space complexity notes.\n\n"
            "---\n"
            "*Phase 1 placeholder response — live Gemini API code generation will be enabled in Phase 2.*"
        )

    if mode.key == "code_debugger":
        return (
            f"**{mode.icon} {mode.label}**\n\n"
            f"Debugging input: *\"{preview}\"*\n\n"
            "Suggested diagnostic checklist:\n"
            "1. **Check the Traceback Line:** Inspect the exact line and variable types right before the error.\n"
            "2. **Verify Boundary Conditions:** Look for empty inputs, `None` values, or off-by-one loop bounds.\n"
            "3. **Isolate & Test:** Run the failing function on a minimal test case.\n\n"
            "---\n"
            "*Phase 1 placeholder response — live Gemini API error diagnosis and fixes will be enabled in Phase 2.*"
        )

    # Default: interview_prep
    return (
        f"**{mode.icon} {mode.label}**\n\n"
        f"Interview topic: *\"{preview}\"*\n\n"
        "Structured interview practice plan:\n"
        "- **Problem Statement & Constraints:** Clarify input sizes and edge cases first.\n"
        "- **Brute-Force Baseline:** Establish a working approach before optimizing.\n"
        "- **Optimal Approach:** Discuss data structures and Big-O time/space tradeoffs.\n"
        "- **Follow-Up Questions:** Practice explaining your reasoning out loud.\n\n"
        "---\n"
        "*Phase 1 placeholder response — interactive Gemini API mock interviews will be enabled in Phase 2.*"
    )
