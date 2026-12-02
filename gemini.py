# CIS-117 Final Project — Numerical Integration Lab
# Gemini commentary for locally calculated results.

import json
import re
from gemini_quiz import local_settings, api_error_message, generate_quiz as request_quiz


def generate_quiz(topic, difficulty=None, count=5):
    """Use the existing five-question Gemini quiz implementation."""
    if count != 5:
        raise ValueError("The quiz contains exactly five questions.")
    return request_quiz(topic)


EXPLANATION_SECTIONS = (
    ("result", "What happened"),
    ("reason", "Why it happened"),
    ("takeaway", "Key takeaway"),
)


def format_explanation(data):
    """Convert structured AI commentary to readable, plain-text sections."""
    if not isinstance(data, dict):
        raise ValueError("Gemini returned an invalid explanation. Try again.")
    sections = []
    for key, heading in EXPLANATION_SECTIONS:
        value = data.get(key)
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Gemini returned an incomplete explanation. Try again.")
        # Tkinter Text does not render Markdown or LaTeX.
        value = value.replace("$", "").replace("**", "").replace("__", "").replace("`", "")
        for marker in (r"\(", r"\)", r"\[", r"\]"):
            value = value.replace(marker, "")
        for command, symbol in ((r"\pi", "π"), (r"\times", "×"),
                                (r"\leq", "≤"), (r"\geq", "≥"),
                                (r"\approx", "≈"), (r"\cdot", "·")):
            value = value.replace(command, symbol)
        value = re.sub(r"\s+", " ", value).strip()
        if not value or len(value) > 800:
            raise ValueError("Gemini returned an invalid explanation section. Try again.")
        sections.append(heading + "\n" + value)
    return "\n\n".join(sections)


def explain_results(experiment, api_key=None):
    """Request commentary grounded in the measured numerical results."""
    key, model = local_settings()
    key = api_key or key
    if not key:
        raise ValueError("Configure a local Gemini API key first.")
    try:
        from google import genai
    except ImportError:
        raise ValueError("Install google-genai with pip before using Gemini.") from None
    prompt = (
        "Explain these already-computed integration results to a Calculus I student. "
        "Return three short plain-text paragraphs in JSON: result, reason, takeaway. "
        "Use one or two sentences per section, around 90 words total. "
        "Use readable Unicode math such as x², π, and |x − 0.5|; no LaTeX, dollar "
        "delimiters, Markdown, headings, bullets, or code fences inside the fields. "
        "Result: identify the best method or ties using the provided errors. "
        "Reason: explain why the function shape or sampling grid matters in this case. "
        "Takeaway: explain what the learner should remember or try next. "
        "Use only supplied numerical results; distinguish n (subintervals or random "
        "samples) from actual function evaluation counts. Do not imply one method "
        "is always best. If Simpson is absent for odd n, it is inapplicable. "
        "For the V-shaped example, distinguish endpoint error cancellation from "
        "exact piecewise-linear or panel-aligned integration. "
        "Data: " + json.dumps(experiment, ensure_ascii=False)
    )
    schema = {"type": "object", "properties": {
        key: {"type": "string"} for key, _ in EXPLANATION_SECTIONS},
        "required": [key for key, _ in EXPLANATION_SECTIONS]}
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
    if not response.text or not response.text.strip():
        raise ValueError("Gemini returned an empty explanation. Try again.")
    try:
        data = json.loads(response.text)
    except (TypeError, ValueError):
        raise ValueError("Gemini returned an unreadable explanation. Try again.") from None
    return format_explanation(data)
