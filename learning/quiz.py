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


# Two practice questions per lesson, available without an API key.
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
        "question": "Compare the trapezoidal and Simpson's rules for f(x) = |x − 0.5| on [0, 1] with n = 2. Which of these two rules is exact?",
        "options": [
            "Simpson's rule only",
            "Trapezoidal rule only",
            "Neither method",
            "Both methods"
        ],
        "correct_index": 1,
        "explanation": "The trapezoids follow both straight sides of the V and give 1/4. Simpson's rule fits one quadratic and gives 1/6."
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
    },
    {
        "topic": "01. Foundations",
        "question": "An estimate is 0.47 and the exact integral is 0.50. What is the absolute error?",
        "options": ["0.03", "−0.03", "0.47", "0.97"],
        "correct_index": 0,
        "explanation": "The absolute error is |0.47 − 0.50| = 0.03."
    },
    {
        "topic": "02. Left Riemann sum",
        "question": "Which x values does the left sum use on [0, 1] with n = 2?",
        "options": ["0.5 and 1", "0.25 and 0.75", "0 and 1", "0 and 0.5"],
        "correct_index": 3,
        "explanation": "The intervals are [0, 0.5] and [0.5, 1]. Their left endpoints are 0 and 0.5."
    },
    {
        "topic": "03. Right Riemann sum",
        "question": "What is the right sum for x² on [0, 1] with n = 2?",
        "options": ["1/8", "5/8", "1/3", "5/4"],
        "correct_index": 1,
        "explanation": "The heights are (1/2)² and 1². Multiplying their sum by the width gives (1/2) × (1/4 + 1) = 5/8."
    },
    {
        "topic": "04. Midpoint Riemann sum",
        "question": "Which two x values does the midpoint rule use on [0, 4] with n = 2?",
        "options": ["0 and 2", "2 and 4", "1 and 3", "0 and 4"],
        "correct_index": 2,
        "explanation": "The intervals [0, 2] and [2, 4] have centers 1 and 3."
    },
    {
        "topic": "05. Trapezoidal rule",
        "question": "Why does the trapezoidal rule overestimate the integral of x² on [0, 1]?",
        "options": [
            "The chords lie above the curve between samples",
            "The function is positive",
            "The method uses only right endpoints",
            "The chords lie below the curve between samples"
        ],
        "correct_index": 0,
        "explanation": "The graph of x² is concave up. Connecting each pair of endpoints adds a little extra area above the curve."
    },
    {
        "topic": "06. Simpson's rule",
        "question": "Which weights does Simpson's rule use for n = 4 before multiplying by h/3?",
        "options": ["1, 2, 2, 2, 1", "1, 2, 4, 2, 1", "1, 4, 1, 4, 1", "1, 4, 2, 4, 1"],
        "correct_index": 3,
        "explanation": "Each panel uses 1, 4, 1. The shared endpoint gets 1 from each panel, so its weight is 2."
    },
    {
        "topic": "07. Monte Carlo integration",
        "question": "On [2, 5], the average of the sampled function values is 4. What is the Monte Carlo estimate?",
        "options": ["4", "12", "20", "4/3"],
        "correct_index": 1,
        "explanation": "Multiply the sample average by the interval width to get 4 × (5 − 2) = 12."
    },
    {
        "topic": "08. Endpoint sums: changing direction",
        "question": "For 4x(1 − x) on [0, 1] with n = 2, how do the left and right sums compare with the exact integral of 2/3?",
        "options": ["Both are too large", "Both are exact", "Both are too small", "They bracket the integral"],
        "correct_index": 2,
        "explanation": "The heights are 0, 1 and 0. Both sums give 1/2, which is below 2/3."
    },
    {
        "topic": "09. Midpoint and trapezoidal: changing curvature",
        "question": "The midpoint rule overestimates one part of an integral by 0.1 and underestimates the rest by 0.1. What is the total absolute error?",
        "options": ["0.2", "0.1", "−0.1", "0"],
        "correct_index": 3,
        "explanation": "The errors cancel before we take the absolute value. The total absolute error is |0.1 − 0.1| = 0."
    },
    {
        "topic": "10. Simpson's rule: sharp corners",
        "question": "Why is Simpson's rule exact for |x − 0.5| on [0, 1] with n = 4?",
        "options": [
            "The corner falls between the two panels",
            "Simpson's rule is exact for every even n on this function",
            "The corner falls at the center of one panel",
            "The function is a single quadratic"
        ],
        "correct_index": 0,
        "explanation": "One panel ends at 0.5 and the other begins there. Each panel covers a straight line, which Simpson's rule integrates exactly."
    },
    {
        "topic": "11. Fixed grids: missed oscillations",
        "question": "For sin²(4πx) on [0, 1], what does the trapezoidal rule give as n changes from 4 to 8?",
        "options": ["0 both times", "0 then 1/2", "1/2 then 0", "0 then 1"],
        "correct_index": 1,
        "explanation": "At n = 4 the grid misses every peak. At n = 8 the new points hit all four peaks, giving a total area of 1/2."
    },
    {
        "topic": "12. Monte Carlo: randomness and reliability",
        "question": "With independent samples and finite, positive variance, what happens to Monte Carlo RMS error when n increases from 100 to 400?",
        "options": ["It doubles", "It stays the same", "It falls to one quarter", "It falls to one half"],
        "correct_index": 3,
        "explanation": "RMS error scales as 1/√n. Multiplying n by 4 divides the error by √4 = 2."
    },
    {
        "topic": "13. Choosing and comparing methods",
        "question": "With n = 10 and shared endpoints reused, how many function evaluations do midpoint and trapezoidal use, respectively?",
        "options": ["10 and 11", "11 and 10", "10 and 20", "11 and 11"],
        "correct_index": 0,
        "explanation": "Ten subintervals have ten midpoints and eleven distinct endpoints."
    }
]


def selected_topics(scope):
    """Return lesson names for the selected quiz scope."""
    if scope == "All lessons":
        return list(LESSONS)
    part = {"Techniques": PART_ONE, "Limitations": PART_TWO}[scope]
    return [name for name, lesson in LESSONS.items() if lesson["part"] == part]


def offline_quiz(scope, count=5):
    """Pick one question per randomly selected lesson."""
    topics = selected_topics(scope)
    if type(count) is not int or not 1 <= count <= len(topics):
        raise ValueError(f"Choose between 1 and {len(topics)} questions.")
    questions = []
    for topic in random.sample(topics, count):
        choices = [q for q in QUESTION_BANK if q["topic"] == topic]
        questions.append(random.choice(choices))
    return questions


def validate_questions(questions, topics, count=5):
    """Check quiz structure and compare repeated questions with known answers."""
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
        # Only exact matches can be checked against the offline answer key.
        for known in QUESTION_BANK:
            if q["question"] == known["question"] and set(options) == set(known["options"]):
                if options[index] != known["options"][known["correct_index"]]:
                    raise ValueError("Answer conflicts with the practice quiz. Try again.")
        if (not isinstance(q.get("explanation"), str) or not q["explanation"].strip()
                or len(q["explanation"]) > 320):
            raise ValueError("Missing or excessively long explanation.")
    return questions
