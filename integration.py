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
    return h * math.fsum(f(a + i*h) for i in range(n))


def right_riemann(f, a, b, n):
    """Approximate the definite integral using right endpoints."""
    h = _step(a, b, n)
    return h * math.fsum(f(a + i*h) for i in range(1, n+1))


def midpoint_riemann(f, a, b, n):
    """Approximate the definite integral using midpoints."""
    h = _step(a, b, n)
    return h * math.fsum(f(a + (i+0.5)*h) for i in range(n))


def trapezoidal(f, a, b, n):
    """Apply composite trapezoidal rule, reusing shared endpoints."""
    h = _step(a, b, n)
    return h * (0.5*f(a) + math.fsum(f(a+i*h) for i in range(1,n)) + 0.5*f(b))


def simpson(f, a, b, n):
    """Apply composite Simpson's 1/3 rule with an even n."""
    h = _step(a, b, n)
    if n % 2:
        raise ValueError("Simpson's rule requires an even n.")
    return h/3 * (f(a) + f(b) + math.fsum(
        (4 if i % 2 else 2)*f(a+i*h) for i in range(1,n)))


def monte_carlo(f, a, b, n, seed=None):
    """Estimate the integral by uniform random sampling."""
    h = _step(a, b, n)
    rng = random.Random(seed)
    width = b - a
    rand = rng.random
    return h * math.fsum(f(a + width * rand()) for _ in range(n))
