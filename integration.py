# CIS-117 Final Project — Numerical Integration Lab
# Six numerical integration methods implemented without external solvers.

import math
import random


def _step(a, b, n):
    """Validate bounds and sample count, returning the signed step."""
    if type(n) is not int or n <= 0:
        raise ValueError("n must be a positive integer.")
    if not math.isfinite(a) or not math.isfinite(b):
        raise ValueError("Bounds must be finite.")
    return (b - a) / n


def left_riemann(f, a, b, n):
    """Approximate the definite integral using left endpoints."""
    h = _step(a, b, n)
    heights = []
    for i in range(n):
        x = a + i * h
        heights.append(f(x))
    return h * math.fsum(heights)


def right_riemann(f, a, b, n):
    """Approximate the definite integral using right endpoints."""
    h = _step(a, b, n)
    heights = []
    for i in range(1, n + 1):
        x = a + i * h
        heights.append(f(x))
    return h * math.fsum(heights)


def midpoint_riemann(f, a, b, n):
    """Approximate the definite integral using midpoints."""
    h = _step(a, b, n)
    heights = []
    for i in range(n):
        x = a + (i + 0.5) * h
        heights.append(f(x))
    return h * math.fsum(heights)


def trapezoidal(f, a, b, n):
    """Apply composite trapezoidal rule, reusing shared endpoints."""
    h = _step(a, b, n)
    first = f(a)
    heights = []
    for i in range(1, n):
        x = a + i * h
        heights.append(f(x))
    last = f(b)
    return h * (0.5 * first + math.fsum(heights) + 0.5 * last)


def simpson(f, a, b, n):
    """Apply composite Simpson's 1/3 rule with an even n."""
    h = _step(a, b, n)
    if n % 2:
        raise ValueError("Simpson's rule requires an even n.")
    first = f(a)
    last = f(b)
    weighted_heights = []
    for i in range(1, n):
        x = a + i * h
        if i % 2 == 0:
            weight = 2
        else:
            weight = 4
        weighted_heights.append(weight * f(x))
    return h / 3 * (first + last + math.fsum(weighted_heights))


def monte_carlo(f, a, b, n, seed=None):
    """Estimate the integral by uniform random sampling."""
    h = _step(a, b, n)
    rng = random.Random(seed)
    heights = []
    for i in range(n):
        x = rng.uniform(a, b)
        heights.append(f(x))
    return h * math.fsum(heights)
