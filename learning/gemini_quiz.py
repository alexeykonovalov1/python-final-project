# CIS-117 Final Project - Numerical Integration Lab
# Gemini quiz generation using the same Google Gen AI SDK as Homework 14.

import json
import os
from pathlib import Path

from learning.lessons import LESSONS
from learning.quiz import selected_topics, validate_questions


def local_settings():
    """Read local .env settings without exposing or committing the key."""
    settings = {}
    path = Path(__file__).resolve().parent.parent / ".env"
    if path.is_file():
        for line in path.read_text(encoding="utf-8-sig").splitlines():
            if line.lstrip().startswith("#"):
                continue
            name, sep, value = line.partition("=")
            if sep and name.strip() in ("GEMINI_API_KEY", "GEMINI_MODEL"):
                settings[name.strip()] = value.strip().strip('"').strip("'")
    key = os.environ.get("GEMINI_API_KEY") or settings.get("GEMINI_API_KEY", "")
    model = (os.environ.get("GEMINI_MODEL") or settings.get("GEMINI_MODEL")
             or "gemini-3.5-flash-lite")
    return key, model


# Both tabs share one in-memory credential for the current session.
_session_key = None


def session_key(parent):
    """Return the session key, asking once with a masked dialog if needed."""
    global _session_key
    if _session_key is None:
        _session_key, _ = local_settings()
    if not _session_key:
        from tkinter import simpledialog
        value = simpledialog.askstring("Gemini API key", "Enter your Gemini API key:",
                                       show="*", parent=parent.winfo_toplevel())
        _session_key = value.strip() if value else ""
    return _session_key


def forget_session_key():
    """Allow a corrected key to be entered on the next request."""
    global _session_key
    _session_key = ""


def api_error_message(error):
    """Describe common SDK failures without exposing raw error data or keys."""
    code = getattr(error, "code", None)
    status = getattr(error, "status", None)
    if code in (401, 403) or status in ("UNAUTHENTICATED", "PERMISSION_DENIED"):
        return "Gemini rejected the API key or its permissions. Enter a valid key."
    if code == 404 or status == "NOT_FOUND":
        return "Gemini model unavailable. Check GEMINI_MODEL in your local configuration."
    if code == 429 or status == "RESOURCE_EXHAUSTED":
        return "Gemini quota or rate limit reached. Try again later."
    if code == 400 or status == "INVALID_ARGUMENT":
        return "Gemini rejected the request. Check the API key and model configuration."
    if isinstance(code, int) and code >= 500:
        return "Gemini service is temporarily unavailable. Try again later."
    return "Gemini request failed. Check your internet connection and configuration."


def request_json_text(prompt, schema, api_key=None):
    """Send a structured request using the shared Gemini configuration."""
    key, model = local_settings()
    key = api_key or key
    if not key:
        raise ValueError("Enter your Gemini API key first.")
    try:
        from google import genai
    except ImportError:
        raise ValueError("Install google-genai with pip before using Gemini.") from None
    try:
        client = genai.Client(api_key=key)
        try:
            response = client.models.generate_content(
                model=model, contents=prompt,
                config={"response_mime_type": "application/json",
                        "response_json_schema": schema})
        finally:
            client.close()
    except Exception as error:
        raise ValueError(api_error_message(error)) from None
    return response.text


def generate_quiz(scope, api_key=None):
    """Generate five lesson-based questions using the Google Gen AI SDK."""
    topics = selected_topics(scope)
    material = "\n\n".join(name + "\n" + "\n".join(
        title + ": " + content for title, content in LESSONS[name]["sections"])
        for name in topics)
    prompt = (
        "Create exactly five distinct conceptual multiple-choice questions for "
        "a Calculus I student, based strictly on the lessons below. Test method "
        "choice, error direction, assumptions, and exceptions as relevant to "
        "these lessons. Use simple examples, not long computations. Each question "
        "must have exactly four distinct options, one unambiguous correct answer "
        "and a short explanation grounded in the lesson. Use the exact lesson "
        "name for topic. Vary correct answer positions. Question max 220 characters, "
        "each option max 110, explanation max 320. Check each answer yourself.\n\n"
        + material)
    schema = {"type": "array", "minItems": 5, "maxItems": 5, "items": {
        "type": "object", "properties": {
            "topic": {"type": "string", "enum": topics},
            "question": {"type": "string"},
            "options": {"type": "array", "minItems": 4, "maxItems": 4,
                        "items": {"type": "string"}},
            "correct_index": {"type": "integer", "minimum": 0, "maximum": 3},
            "explanation": {"type": "string"}},
        "required": ["topic", "question", "options", "correct_index", "explanation"]}}
    response_text = request_json_text(prompt, schema, api_key)
    try:
        questions = json.loads(response_text)
    except (TypeError, ValueError):
        raise ValueError("Gemini did not return usable questions. Try again.") from None
    return validate_questions(questions, topics)
