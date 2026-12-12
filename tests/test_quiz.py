# CIS-117 Final Project - Numerical Integration Lab
# Offline quiz scoring tests.

import unittest
from learning.quiz import (DEMO_QUESTIONS, grade_quiz, offline_quiz, selected_topics,
                  validate_questions, QUESTION_BANK)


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

    def test_offline_bank(self):
        """Check every question, including the ones a random quiz skips."""
        topics = selected_topics("All lessons")
        validate_questions(QUESTION_BANK, topics, len(QUESTION_BANK))
        for topic in topics:
            self.assertGreaterEqual(sum(q["topic"] == topic for q in QUESTION_BANK), 2)

    def test_offline_scopes(self):
        """Each scope yields five valid questions and can be scored."""
        for scope in ("All lessons", "Techniques", "Limitations"):
            questions = offline_quiz(scope)
            self.assertEqual(len({q["topic"] for q in questions}), 5)
            self.assertEqual(validate_questions(questions, selected_topics(scope)), questions)
            self.assertEqual(grade_quiz(questions, [q["correct_index"] for q in questions]), (5, 5))

    def test_bad_generated_key(self):
        """Reject an answer index outside the four options."""
        questions = [dict(q) for q in offline_quiz("All lessons")]
        questions[0]["correct_index"] = 4
        with self.assertRaises(ValueError):
            validate_questions(questions, selected_topics("All lessons"))

    def test_known_answer_with_reordered_options(self):
        """Compare the answer text even when Gemini changes the option order."""
        question = dict(QUESTION_BANK[0])
        question["options"] = list(reversed(question["options"]))
        question["correct_index"] = 3 - question["correct_index"]
        topics = selected_topics("All lessons")
        validate_questions([question], topics, count=1)
        question["correct_index"] = (question["correct_index"] + 1) % 4
        with self.assertRaises(ValueError):
            validate_questions([question], topics, count=1)

    def test_duplicate_generated_question(self):
        """Reject repeated questions."""
        questions = offline_quiz("All lessons")
        questions[1] = dict(questions[0])
        with self.assertRaises(ValueError):
            validate_questions(questions, selected_topics("All lessons"))


if __name__ == "__main__":
    unittest.main()
