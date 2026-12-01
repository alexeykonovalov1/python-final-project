# CIS-117 Final Project — Numerical Integration Lab
# Gemini commentary for locally calculated results.

import json
from gemini_quiz import local_settings, generate_quiz as request_quiz


def generate_quiz(topic, difficulty=None, count=5):
    """Use the existing five-question Gemini quiz implementation."""
    if count != 5:
        raise ValueError("The quiz contains exactly five questions.")
    return request_quiz(topic)


def explain_results(experiment):
    """Request commentary grounded in the measured numerical results."""
    key, model = local_settings()
    if not key:
        raise ValueError("Configure a local Gemini API key first.")
    from google import genai
    prompt = (
        "Explain these already-computed integration results to a Calculus I student "
        "in at most 120 words. Use the supplied numerical values, never invent new "
        "measurements, identify ties and the role of function shape or sample "
        "alignment, and distinguish Monte Carlo randomness from deterministic error. "
        "Do not imply a method is always best. Data: " + json.dumps(experiment)
    )
    client = genai.Client(api_key=key)
    try:
        response = client.models.generate_content(model=model,contents=prompt)
        if not response.text:
            raise ValueError("Empty explanation.")
        return response.text.strip()[:2000]
    finally:
        client.close()
