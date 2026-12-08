# CIS-117 Final Project - Numerical Integration Lab
# Gemini commentary for locally calculated results.

import json
import re
from learning.gemini_quiz import request_json_text, generate_quiz as request_quiz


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
    response_text = request_json_text(prompt, schema, api_key)
    if not response_text or not response_text.strip():
        raise ValueError("Gemini returned an empty explanation. Try again.")
    try:
        data = json.loads(response_text)
    except (TypeError, ValueError):
        raise ValueError("Gemini returned an unreadable explanation. Try again.") from None
    return format_explanation(data)
