# CIS-117 Final Project — Numerical Integration Lab
# Offline quiz scoring tests.

import unittest
from quiz import DEMO_QUESTIONS, grade_quiz


class TestQuiz(unittest.TestCase):
    """Check the quiz scoring logic."""

    def test_correct_answer(self):
        """A correct selection earns one point."""
        self.assertEqual(grade_quiz(DEMO_QUESTIONS, [0]), (1, 1))

    def test_incorrect_answer(self):
        """An incorrect selection earns zero points."""
        self.assertEqual(grade_quiz(DEMO_QUESTIONS, [1]), (0, 1))

    def test_missing_answer(self):
        """Reject an incomplete answer list."""
        with self.assertRaises(ValueError):
            grade_quiz(DEMO_QUESTIONS, [])


if __name__ == "__main__":
    unittest.main()
