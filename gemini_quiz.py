# CIS-117 Final Project — Numerical Integration Lab
# Gemini quiz generation using the same Google Gen AI SDK as Homework 14.

import json
import os
from pathlib import Path

from lessons import LESSONS
from quiz import selected_topics, validate_questions


def local_settings():
    """Read local .env settings without exposing or committing the key."""
    settings = {}
    path = Path(__file__).with_name(".env")
    if path.is_file():
        for line in path.read_text(encoding="utf-8-sig").splitlines():
            name, sep, value = line.partition("=")
            if sep and name.strip() in ("GEMINI_API_KEY", "GEMINI_MODEL"):
                settings[name.strip()] = value.strip().strip('"').strip("'")
    key = os.environ.get("GEMINI_API_KEY") or settings.get("GEMINI_API_KEY", "")
    model = (os.environ.get("GEMINI_MODEL") or settings.get("GEMINI_MODEL")
             or "gemini-3.5-flash-lite")
    return key, model


def generate_quiz(scope, api_key=None):
    """Generate five lesson-based questions using the Google Gen AI SDK."""
    key, model = local_settings()
    key = api_key or key
    if not key:
        raise ValueError("Enter your Gemini API key first.")
    try:
        from google import genai
    except ImportError:
        raise ValueError("Install google-genai with pip before using Gemini.") from None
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
    # Same client and generate_content call as the Colab lab.
    try:
        client = genai.Client(api_key=key)
        try:
            response = client.models.generate_content(
                model=model,
                contents=prompt,
                config={"response_mime_type": "application/json",
                        "response_json_schema": schema},
            )
        finally:
            client.close()
    except Exception:
        # Do not display raw API errors that might include credentials.
        raise ValueError("Gemini request failed. Check your API key, model, quota and connection.") from None
    try:
        questions = json.loads(response.text)
    except (TypeError, ValueError):
        raise ValueError("Gemini did not return usable questions. Try again.") from None
    return validate_questions(questions, topics)
