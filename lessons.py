# CIS-117 Final Project — Numerical Integration Lab
# Learning content starter. Full mathematical derivations will be added later.

LESSONS = {
    "Left Riemann sum": "Approximates a definite integral with rectangles using left endpoints.",
    "Right Riemann sum": "Uses right endpoints for the heights of the rectangles.",
    "Midpoint Riemann sum": "Uses the midpoint of each subinterval to choose rectangle heights.",
    "Trapezoidal rule": "Approximates the curve over each subinterval using a straight line.",
    "Simpson's rule": "Approximates the curve using quadratic interpolants over pairs of subintervals.",
    "Monte Carlo integration": "Uses random samples to estimate an integral.",
}


def get_lesson(method):
    """Return the introductory lesson for the selected integration method."""
    return LESSONS.get(method, "Choose an integration method.")


# TODO: Add formulas, derivations, visuals, limitations, and worked examples.
