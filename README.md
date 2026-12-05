# AI Student Assistant

An AI-powered study companion built with Python, Streamlit, and the Google Gemini API to help students learn programming, understand computer science concepts, generate code, debug errors, and prepare for technical interviews.

## Project Phases

- **Phase 1 (Completed):** Project structure, dark-themed Streamlit chatbot UI, sidebar navigation, welcome screen, and chat bubbles.
- **Phase 2 (Completed):** Google Gemini API integration (`google-genai` + `python-dotenv`), student-friendly tutor instructions, loading indicators, and error handling.
- **Phase 3 (Current):** Six core AI features built into a unified modular architecture:
  1. **Programming Q&A** (Python, Java, C, C++, HTML, CSS, JavaScript; Beginner/Intermediate/Advanced)
  2. **Concept Explanation** (Definition, Explanation, Syntax, Example Program, Line-by-Line Explanation, Advantages, Real-World Application)
  3. **Code Generator** (Complete code, syntax highlighting, explanation, sample I/O, Copy Code, Download Code)
  4. **Code Debugger** (Static error identification, explanation, corrected code, unified diff view)
  5. **Interview Preparation** (Subject/language, Beginner/Intermediate/Advanced difficulty, topic-organized Q&A)
  6. **Continuous Conversation** (Session-state memory, contextual follow-ups, duplicate prevention, New Chat & Clear Chat)
- **Phase 4 (Upcoming):** SQLite persistence for saving and revisiting conversations.

## Project Structure

```text
Chatbot/
├── app.py                      # Main Streamlit entry point & feature router
├── requirements.txt            # Python dependencies
├── README.md                   # Setup and usage guide
├── .env.example                # Environment variable template
├── .env                        # Local API key and model config (ignored by Git)
├── .gitignore                  # Git ignore rules (.venv, .env, secrets, *.db)
├── .streamlit/
│   └── config.toml             # Dark theme and server defaults
├── backend/
│   ├── __init__.py
│   ├── gemini.py               # Shared Gemini client init, model config, error handling
│   ├── prompts.py              # Prompt templates and code block extraction helpers
│   ├── chatbot.py              # Programming Q&A & Continuous Conversation logic
│   ├── concept_explainer.py    # Concept Explanation backend
│   ├── code_generator.py       # Code Generator backend & validation
│   ├── code_debugger.py        # Code Debugger backend & unified diff builder
│   └── interview.py            # Interview Preparation backend
└── src/
    ├── __init__.py
    ├── config.py               # App constants, supported languages, system prompt
    ├── mock_responses.py       # Legacy Phase 1 placeholder response helper
    └── ui/
        ├── __init__.py
        ├── styles.py           # Dark-theme CSS & monospace code styling
        ├── sidebar.py          # Sidebar navigation, New Chat & Clear Conversation
        ├── chat.py             # Programming Q&A & Continuous Conversation UI
        └── features.py         # Dedicated UI views for Concept, Generator, Debugger & Interview
```

## Installation

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Configuration

Add your Google Gemini API key to `.env` in the project root (see `.env.example`):

```env
GEMINI_API_KEY=your_actual_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

## Running the App

```powershell
streamlit run app.py
```
