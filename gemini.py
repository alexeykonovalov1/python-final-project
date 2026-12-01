# CIS-117 Final Project — Numerical Integration Lab
# Gemini API integration; do not hard-code credentials.


def suggest_integral(topic):
    """Request a practice integral from Gemini."""
    # TODO: Validate and parse the response without executing generated code.
    raise NotImplementedError


def explain_results(experiment):
    """Request an explanation of locally calculated comparison results."""
    raise NotImplementedError


def generate_quiz(topic, difficulty, count=5):
    """Request at least five structured questions for the selected topic."""
    if count < 5:
        raise ValueError("A full quiz must contain at least five questions.")
    # TODO: Connect to Gemini and parse a JSON response.
    # TODO: Validate question schema, options and correct_index.
    # TODO: Independently verify mathematical keys; reject unverifiable questions.
    # Never execute model-generated Python code.
    raise NotImplementedError
