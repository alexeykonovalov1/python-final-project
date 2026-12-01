# CIS-117 Final Project — Numerical Integration Lab
# Gemini quiz generation through the REST API; no extra package is required.

import json
import os
import re
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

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
             or "gemini-3.8-flash")
    return key, model


def generate_quiz(scope):
    """Ask Gemini for five conceptual questions based only on selected lessons."""
    key, model = local_settings()
    if not key:
        raise ValueError("Add GEMINI_API_KEY to your local .env file first.")
    if not re.fullmatch(r"[A-Za-z0-9._-]+", model):
        raise ValueError("Invalid GEMINI_MODEL setting.")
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
    body = {"contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseMimeType": "application/json",
                                 "responseJsonSchema": schema}}
    request = Request(
        "https://generativelanguage.googleapis.com/v1beta/models/" + model
        + ":generateContent", data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json", "x-goog-api-key": key},
        method="POST")
    try:
        with urlopen(request, timeout=45) as response:
            result = json.load(response)
    except HTTPError as error:
        raise ValueError(f"Gemini returned HTTP {error.code}. Check key, model and quota.") from None
    except (URLError, TimeoutError):
        raise ValueError("Could not reach Gemini. Check your connection and try again.") from None
    try:
        parts = result["candidates"][0]["content"]["parts"]
        text = "".join(part.get("text", "") for part in parts if not part.get("thought"))
        questions = json.loads(text)
    except (KeyError, IndexError, TypeError, ValueError):
        raise ValueError("Gemini did not return usable questions. Try again.") from None
    return validate_questions(questions, topics)
