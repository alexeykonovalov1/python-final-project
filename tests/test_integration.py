# CIS-117 Final Project — Numerical Integration Lab
# Test scaffold. Enable each test when implementing its method.

import unittest


class TestIntegration(unittest.TestCase):
    """Planned correctness tests for the numerical methods."""

    @unittest.skip("Left Riemann sum not implemented")
    def test_left_riemann(self):
        """Compare a known integral with its left endpoint approximation."""

    @unittest.skip("Right Riemann sum not implemented")
    def test_right_riemann(self):
        """Compare a known integral with its right endpoint approximation."""

    @unittest.skip("Midpoint Riemann sum not implemented")
    def test_midpoint_riemann(self):
        """Check accuracy on a smooth integrand."""

    @unittest.skip("Trapezoidal rule not implemented")
    def test_trapezoidal(self):
        """Check exactness for a linear function."""

    @unittest.skip("Simpson's rule not implemented")
    def test_simpson(self):
        """Check cubic exactness and rejection of odd subdivision counts."""

    @unittest.skip("Monte Carlo integration not implemented")
    def test_monte_carlo(self):
        """Check reproducibility with a fixed random seed."""


if __name__ == "__main__":
    unittest.main()
