# CIS-117 Final Project - Numerical Integration Lab
# Quiz data and grading; numerical integration methods remain separate.

import random
from learning.lessons import LESSONS, PART_ONE, PART_TWO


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


# One reviewed conceptual question for every lesson; used without an API key.
QUESTION_BANK = [
    {
        "topic": "01. Foundations",
        "question": "What does a definite integral represent?",
        "options": [
            "Always a positive geometric area",
            "Signed area, with contributions below the x-axis negative",
            "Only the largest function value",
            "The length of the graph"
        ],
        "correct_index": 1,
        "explanation": "A definite integral adds signed contributions above and below the x-axis."
    },
    {
        "topic": "02. Left Riemann sum",
        "question": "For a strictly decreasing function, how does a left Riemann sum compare with the exact integral?",
        "options": [
            "It underestimates",
            "It is always exact",
            "It overestimates",
            "The interval width determines the direction"
        ],
        "correct_index": 2,
        "explanation": "The left endpoint is higher than the function elsewhere in each subinterval."
    },
    {
        "topic": "03. Right Riemann sum",
        "question": "For a strictly increasing function, which endpoint sum is an overestimate?",
        "options": [
            "Right Riemann sum",
            "Left Riemann sum",
            "Both endpoint sums",
            "Neither endpoint sum"
        ],
        "correct_index": 0,
        "explanation": "Right endpoints have the largest function value on each subinterval."
    },
    {
        "topic": "04. Midpoint Riemann sum",
        "question": "What property predicts the midpoint rule's usual error direction?",
        "options": [
            "The sign of the function",
            "The length of the interval alone",
            "Whether the function is increasing",
            "Whether the curve is concave up or down"
        ],
        "correct_index": 3,
        "explanation": "For consistent convexity the midpoint rule underestimates; for consistent concavity down it overestimates."
    },
    {
        "topic": "05. Trapezoidal rule",
        "question": "Why is the trapezoidal rule exact for a linear function?",
        "options": [
            "Its sample points are random",
            "Straight chords coincide with the function",
            "It uses only midpoint heights",
            "It always cancels every type of error"
        ],
        "correct_index": 1,
        "explanation": "The straight line through adjacent samples is exactly the original linear function."
    },
    {
        "topic": "06. Simpson's rule",
        "question": "Why must composite Simpson's rule use an even number of subintervals?",
        "options": [
            "It ignores the first endpoint",
            "It takes an average of random samples",
            "Each quadratic panel spans two subintervals",
            "It only integrates even functions"
        ],
        "correct_index": 2,
        "explanation": "A Simpson panel uses three equally spaced points across two subintervals."
    },
    {
        "topic": "07. Monte Carlo integration",
        "question": "Why can two Monte Carlo runs with the same sample count give different estimates?",
        "options": [
            "The exact integral changes",
            "The interval width changes automatically",
            "Each run uses a different formula",
            "Independent random sample locations can differ"
        ],
        "correct_index": 3,
        "explanation": "Monte Carlo estimates depend on randomly chosen function evaluations."
    },
    {
        "topic": "08. Endpoint sums: changing direction",
        "question": "If left and right sums agree for a nonmonotonic function, what can you conclude?",
        "options": [
            "The sums need not equal the exact integral",
            "The sums must be exact",
            "Both sums must overestimate",
            "The function must be constant"
        ],
        "correct_index": 0,
        "explanation": "Endpoint agreement alone does not guarantee accuracy; the function may rise and fall."
    },
    {
        "topic": "09. Midpoint and trapezoidal: changing curvature",
        "question": "What can happen when a function changes curvature across the interval?",
        "options": [
            "The integral becomes undefined",
            "Both rules must overestimate",
            "Positive and negative errors may cancel",
            "Midpoint cannot be used"
        ],
        "correct_index": 2,
        "explanation": "A change in curvature removes the universal error-direction guarantee; errors can cancel."
    },
    {
        "topic": "10. Simpson's rule: sharp corners",
        "question": "For f(x) = |x − 0.5| on [0, 1] with n = 2, which method is exact?",
        "options": [
            "Simpson's rule only",
            "Trapezoidal rule only",
            "Neither method",
            "Both methods"
        ],
        "correct_index": 1,
        "explanation": "The corner aligns with the trapezoidal grid. A single Simpson quadratic cannot match both linear pieces."
    },
    {
        "topic": "11. Fixed grids: missed oscillations",
        "question": "How can a fixed sampling grid miss a smooth oscillating function?",
        "options": [
            "Every smooth function has a constant integral",
            "A grid never samples endpoints",
            "Oscillations make all methods exact",
            "Sample points may all land at zeros and miss peaks"
        ],
        "correct_index": 3,
        "explanation": "A coarse or poorly aligned grid may fail to capture peaks between samples."
    },
    {
        "topic": "12. Monte Carlo: randomness and reliability",
        "question": "Does increasing the Monte Carlo sample count guarantee a smaller error on every individual run?",
        "options": [
            "No; typical error decreases, but one run can get worse",
            "Yes, for any integrable function",
            "Yes, if the sample count is even",
            "No; sample count has no effect on typical accuracy"
        ],
        "correct_index": 0,
        "explanation": "With finite variance, RMS error decreases with sample count, not necessarily the error of each individual run."
    },
    {
        "topic": "13. Choosing and comparing methods",
        "question": "What is a fair way to compare the computational cost of numerical integration methods?",
        "options": [
            "Use the same color on their graphs",
            "Compare only the number of subintervals",
            "Compare the actual number of function evaluations",
            "Use the method with the longest formula"
        ],
        "correct_index": 2,
        "explanation": "Different methods use different numbers of evaluations for the same number of subintervals."
    }
]


def selected_topics(scope):
    """Return lesson names for the selected quiz scope."""
    if scope == "All lessons":
        return list(LESSONS)
    part = {"Techniques": PART_ONE, "Limitations": PART_TWO}[scope]
    return [name for name, lesson in LESSONS.items() if lesson["part"] == part]


def offline_quiz(scope, count=5):
    """Select five distinct reviewed questions from the requested lessons."""
    topics = selected_topics(scope)
    pool = [question for question in QUESTION_BANK if question["topic"] in topics]
    if type(count) is not int or not 1 <= count <= len(pool):
        raise ValueError(f"Choose between 1 and {len(pool)} questions.")
    return random.sample(pool, count)


def validate_questions(questions, topics, count=5):
    """Validate structure, allowed topics, unique stems and answer indices."""
    if not isinstance(questions, list) or len(questions) != count:
        raise ValueError("Expected exactly five questions.")
    seen = set()
    for q in questions:
        if not isinstance(q, dict) or q.get("topic") not in topics:
            raise ValueError("Question topic is outside the selected lessons.")
        if not isinstance(q.get("question"), str) or not q["question"].strip():
            raise ValueError("Missing question text.")
        stem = q["question"].strip().casefold()
        if stem in seen or len(q["question"]) > 220:
            raise ValueError("Duplicate or excessively long question.")
        seen.add(stem)
        options = q.get("options")
        if (not isinstance(options, list) or len(options) != 4
                or any(not isinstance(o, str) or not o.strip() or len(o) > 110
                       for o in options)
                or len({o.strip().casefold() for o in options}) != 4):
            raise ValueError("Expected four distinct, concise options.")
        index = q.get("correct_index")
        if type(index) is not int or not 0 <= index < 4:
            raise ValueError("Invalid answer index.")
        if (not isinstance(q.get("explanation"), str) or not q["explanation"].strip()
                or len(q["explanation"]) > 320):
            raise ValueError("Missing or excessively long explanation.")
    return questions


# TODO: Review AI-generated mathematical answer keys before final submission.
