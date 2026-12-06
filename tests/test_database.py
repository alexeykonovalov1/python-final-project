# CIS-117 Final Project - Numerical Integration Lab
# Test local SQLite persistence without touching real saved records.

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import database


class TestDatabase(unittest.TestCase):
    """Check initialization and round-trip persistence."""

    def setUp(self):
        """Use a fresh temporary database for every test."""
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path_patch = patch.object(database, "DATABASE_PATH",
                                       Path(self.temp.name) / "test.sqlite3")
        self.path_patch.start()
        self.addCleanup(self.path_patch.stop)

    def test_empty_history(self):
        """New databases have no saved records."""
        self.assertEqual(database.load_experiments(), [])
        self.assertEqual(database.load_quiz_attempts(), [])

    def test_experiment_round_trip(self):
        """Save and retrieve comparison data in newest-first order."""
        first = {"function": "x²", "n": 4, "exact": 1/3, "results": []}
        second = dict(first, n=8)
        database.save_experiment(first)
        second_id = database.save_experiment(second)
        records = database.load_experiments()
        self.assertEqual(records[0]["id"], second_id)
        self.assertEqual([r["n"] for r in records], [8, 4])
        self.assertEqual(records[0]["exact"], 1/3)

    def test_payload_metadata_is_overridden(self):
        """Database metadata takes precedence over user payload keys."""
        row_id = database.save_experiment({"id":-1,"created_at":"invalid"})
        record = database.load_experiments()[0]
        self.assertEqual(record["id"],row_id)
        self.assertNotEqual(record["created_at"],"invalid")

    def test_quiz_round_trip(self):
        """Preserve questions, selected answers, and score."""
        questions = [{"question": "Example?", "options": ["A", "B"],
                      "correct_index": 0, "explanation": "A is correct."}]
        database.save_quiz_attempt("Techniques", "Offline", questions, [0], 1)
        record = database.load_quiz_attempts()[0]
        self.assertEqual(record["questions"], questions)
        self.assertEqual(record["answers"], [0])
        self.assertEqual(record["score"], 1)
        self.assertEqual(record["topic"], "Techniques")


if __name__ == "__main__":
    unittest.main()
