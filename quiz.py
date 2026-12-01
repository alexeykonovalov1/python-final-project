# CIS-117 Final Project — Numerical Integration Lab
# Quiz data and grading; numerical integration methods remain separate.

DEMO_QUESTIONS = [
    {
        "question": "For f(x) = x² on [0, 2], will a left Riemann sum underestimate or overestimate the exact integral?",
        "options": ["Underestimate", "Overestimate", "Equal the integral", "Cannot determine"],
        "correct_index": 0,
        "explanation": "The function is increasing on this interval, so left-endpoint rectangles lie below the curve.",
    }
]


def grade_quiz(questions, answers):
    """Return the number of correct answers and the total question count."""
    if len(questions) != len(answers):
        raise ValueError("Provide one answer per question.")
    score = 0
    for question, answer in zip(questions, answers):
        if answer == question["correct_index"]:
            score += 1
    return score, len(questions)


# TODO: Generate at least five questions through Gemini.
# TODO: Verify questions and numerical answers before including them in a quiz.
# TODO: Store completed attempts and individual answers in SQLite.
