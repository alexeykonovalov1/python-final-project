# CIS-117 Final Project - Numerical Integration Lab
# Numerical comparisons and reproducible convergence measurements.

import math
from time import perf_counter
from numerical.integration import (left_riemann, right_riemann, midpoint_riemann,
                         trapezoidal, simpson, monte_carlo)

# Curated examples on [0,1] with analytically known integrals.
EXAMPLES = {
    "x²": (lambda x: x*x, 1/3),
    "x³": (lambda x: x**3, 1/4),
    "eˣ": (math.exp, math.e-1),
    "sin(πx)": (lambda x: math.sin(math.pi*x), 2/math.pi),
    "|x − 0.5|": (lambda x: abs(x-.5), 1/4),
    "sin²(4πx)": (lambda x: math.sin(4*math.pi*x)**2, 1/2),
    "4x(1 − x)": (lambda x: 4*x*(1-x), 2/3),
}
METHODS = {
    "Left": left_riemann, "Right": right_riemann,
    "Midpoint": midpoint_riemann, "Trapezoidal": trapezoidal,
    "Simpson": simpson, "Monte Carlo": monte_carlo,
}


def compare_methods(f, a, b, n, exact_value, seed=None):
    """Return measured estimates, errors, seconds and evaluation counts."""
    rows = []
    for name, method in METHODS.items():
        if name == "Simpson" and n % 2:
            continue
        evaluations = 0

        def counted(x):
            """Count every evaluation of the integrand."""
            nonlocal evaluations
            evaluations += 1
            return f(x)

        start = perf_counter()
        if name == "Monte Carlo":
            value = method(counted, a, b, n, seed=seed)
        else:
            value = method(counted, a, b, n)
        seconds = perf_counter() - start
        rows.append({"method": name, "n": n, "approximation": value,
                     "error": abs(value-exact_value), "seconds": seconds,
                     "evaluations": evaluations})
    return rows


def convergence_study(f, a, b, sample_sizes, exact_value):
    """Measure deterministic errors and Monte Carlo RMS errors (20 trials)."""
    results = []
    for n in sample_sizes:
        for row in compare_methods(f, a, b, n, exact_value, seed=0):
            if row["method"] == "Monte Carlo":
                errors = [row["approximation"] - exact_value]
                for i in range(1, 20):
                    estimate = monte_carlo(f, a, b, n, seed=i)
                    errors.append(estimate - exact_value)
                squared_errors = []
                for error in errors:
                    squared_errors.append(error ** 2)
                row["error"] = math.sqrt(math.fsum(squared_errors) / len(errors))
                row["error_type"] = "RMS (20 trials)"
            else:
                row["error_type"] = "absolute"
            results.append(row)
    return results


def prediction_summary(experiment):
    """Find the most accurate methods and assess the saved prediction."""
    rows = experiment.get("results", [])
    prediction = experiment.get("prediction") or "No prediction"
    if not rows:
        return [], "Unavailable"
    best = min(row["error"] for row in rows)
    tolerance = max(1e-15, best * 1e-9)
    winners = []
    for row in rows:
        if abs(row["error"] - best) <= tolerance:
            winners.append(row["method"])
    if prediction == "No prediction":
        outcome = "Not predicted"
    elif prediction not in {row["method"] for row in rows}:
        outcome = "N/A"
    else:
        outcome = "Correct" if prediction in winners else "Incorrect"
    return winners, outcome
