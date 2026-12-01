# CIS-117 Final Project — Numerical Integration Lab
# Numerical integration methods. Implement each method from scratch.
# f is a callable, a and b are integration bounds, n is a positive integer.


def left_riemann(f, a, b, n):
    """Approximate the definite integral using left endpoints."""
    raise NotImplementedError("TODO: implement left Riemann sum")


def right_riemann(f, a, b, n):
    """Approximate the definite integral using right endpoints."""
    raise NotImplementedError("TODO: implement right Riemann sum")


def midpoint_riemann(f, a, b, n):
    """Approximate the definite integral using midpoints."""
    raise NotImplementedError("TODO: implement midpoint Riemann sum")


def trapezoidal(f, a, b, n):
    """Approximate the definite integral using the trapezoidal rule."""
    raise NotImplementedError("TODO: implement trapezoidal rule")


def simpson(f, a, b, n):
    """Approximate the integral using composite Simpson's rule; n must be even."""
    raise NotImplementedError("TODO: implement Simpson's rule")


def monte_carlo(f, a, b, n, seed=None):
    """Approximate the integral using n random samples and an optional seed."""
    raise NotImplementedError("TODO: implement Monte Carlo integration")
