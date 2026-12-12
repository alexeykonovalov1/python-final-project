# CIS-117 Final Project - Numerical Integration Lab
# Test each numerical method with known results.

import unittest
from numerical.integration import *
from numerical.experiments import EXAMPLES, compare_methods, convergence_study, prediction_summary
from learning.lessons import get_lesson


class TestIntegration(unittest.TestCase):
    """Check numerical correctness, validation and reproducibility."""

    def test_endpoint_and_midpoint(self):
        """Use the worked example from Learn."""
        f = lambda x: x*x
        self.assertAlmostEqual(left_riemann(f,0,1,2), .125)
        self.assertAlmostEqual(right_riemann(f,0,1,2), .625)
        self.assertAlmostEqual(midpoint_riemann(f,0,1,2), .3125)
        self.assertAlmostEqual(trapezoidal(f,0,1,2), .375)

    def test_simpson(self):
        """Verify cubic exactness and the corner counterexample."""
        self.assertAlmostEqual(simpson(lambda x:x**3,0,1,2), .25)
        self.assertAlmostEqual(simpson(lambda x:abs(x-.5),0,1,2), 1/6)
        self.assertAlmostEqual(simpson(lambda x:abs(x-.5),0,1,4), .25)
        self.assertAlmostEqual(trapezoidal(lambda x:abs(x-.5),0,1,2), .25)

    def test_missed_oscillations(self):
        """Check Lesson 11 against the function used in Experiment."""
        f, exact = EXAMPLES["sin²(4πx)"]
        self.assertAlmostEqual(exact, 1/2)
        for method in (left_riemann, right_riemann, trapezoidal):
            self.assertAlmostEqual(method(f, 0, 1, 4), 0)
            self.assertAlmostEqual(method(f, 0, 1, 8), 1/2)
        self.assertAlmostEqual(midpoint_riemann(f, 0, 1, 4), 1)
        self.assertAlmostEqual(midpoint_riemann(f, 0, 1, 8), 1/2)
        self.assertAlmostEqual(simpson(f, 0, 1, 4), 0)
        self.assertAlmostEqual(simpson(f, 0, 1, 8), 2/3)
        self.assertAlmostEqual(simpson(f, 0, 1, 16), 1/2)

        # The original mistake was in the lesson text used by Learn and Gemini.
        lesson = get_lesson("11. Fixed grids: missed oscillations")
        sections = dict(lesson["sections"])
        self.assertIn("all 0", sections["n = 4"])
        self.assertIn("all 1/2", sections["n = 8"])
        self.assertIn("2/3", sections["n = 8"])

    def test_invalid_counts(self):
        """Reject odd Simpson counts and nonpositive counts."""
        for method in (left_riemann,right_riemann,midpoint_riemann,trapezoidal,simpson,monte_carlo):
            with self.assertRaises(ValueError):
                method(lambda x:x,0,1,0)
        with self.assertRaises(ValueError):
            simpson(lambda x:x,0,1,3)

    def test_constant_and_reversed_bounds(self):
        """All methods integrate a constant and preserve orientation."""
        for method in (left_riemann,right_riemann,midpoint_riemann,trapezoidal,simpson,monte_carlo):
            self.assertAlmostEqual(method(lambda x:3,2,0,10),-6)
            self.assertAlmostEqual(method(lambda x:3,1,1,10),0)

    def test_monte_carlo(self):
        """Check deterministic seeding and reasonable accuracy."""
        a = monte_carlo(lambda x:x*x,0,1,10000,seed=17)
        self.assertEqual(a,monte_carlo(lambda x:x*x,0,1,10000,seed=17))
        self.assertLess(abs(a-1/3),.02)

    def test_comparison(self):
        """Verify actual function evaluation counts."""
        rows = compare_methods(lambda x:x*x,0,1,4,1/3,seed=1)
        self.assertEqual([r["evaluations"] for r in rows],[4,4,4,5,5,4])
        self.assertEqual(len(convergence_study(lambda x:x*x,0,1,[2,4],1/3)),12)


class TestPredictions(unittest.TestCase):
    """Check saved predictions, ties and unavailable methods."""

    def test_prediction_outcomes(self):
        """Use the same assessment for current and historical experiments."""
        rows = [{"method": "Left", "error": .1},
                {"method": "Midpoint", "error": .01},
                {"method": "Trapezoidal", "error": .01}]
        for prediction, outcome in (("Left", "Incorrect"), ("Midpoint", "Correct"),
                                    ("Trapezoidal", "Correct"), ("Simpson", "N/A"),
                                    ("No prediction", "Not predicted")):
            with self.subTest(prediction=prediction):
                self.assertEqual(prediction_summary({"results": rows, "prediction": prediction}),
                                 (["Midpoint", "Trapezoidal"], outcome))

    def test_near_exact_simpson_not_tied_with_midpoint(self):
        """Distinguish genuinely smaller errors at large n."""
        for f, exact in ((lambda x:x*x, 1/3), (lambda x:x**3, 1/4)):
            rows = compare_methods(f,0,1,10000,exact,seed=117)
            self.assertEqual(prediction_summary({"results":rows,"prediction":"Simpson"}),
                             (["Simpson"],"Correct"))

    def test_missing_prediction(self):
        """Older records without a prediction must not be marked incorrect."""
        self.assertEqual(prediction_summary({"results": [{"method": "Left", "error": .1}]}),
                         (["Left"], "Not predicted"))


if __name__ == "__main__":
    unittest.main()
