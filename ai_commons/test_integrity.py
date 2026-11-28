
import unittest

from ai_commons.integrity import (
    calculate_hash,
    add_integrity_hash,
    verify_integrity,
)


class TestReportIntegrity(unittest.TestCase):

    def setUp(self):
        self.report = {
            "session_id": "session-001",
            "question": "How can humanity cooperate?",
            "recommendations": [
                "Support international research."
            ],
        }

    def test_hash_generation(self):
        result = calculate_hash(self.report)

        self.assertEqual(len(result), 64)

    def test_identical_reports_have_same_hash(self):
        first = calculate_hash(self.report)
        second = calculate_hash(self.report)

        self.assertEqual(first, second)

    def test_hash_added_to_copy(self):
        protected = add_integrity_hash(self.report)

        self.assertIn("integrity_hash", protected)

        self.assertNotIn(
            "integrity_hash",
            self.report
        )

    def test_valid_report_passes_verification(self):
        protected = add_integrity_hash(self.report)

        self.assertTrue(
            verify_integrity(protected)
        )

    def test_modified_report_fails_verification(self):
        protected = add_integrity_hash(self.report)

        protected["question"] = "A different question"

        self.assertFalse(
            verify_integrity(protected)
        )

    def test_missing_hash_fails_verification(self):
        self.assertFalse(
            verify_integrity(self.report)
        )

    def test_non_dictionary_rejected(self):
        with self.assertRaises(ValueError):
            calculate_hash("invalid report")

    def test_hash_field_does_not_change_calculation(self):
        protected = add_integrity_hash(self.report)

        self.assertEqual(
            calculate_hash(self.report),
            calculate_hash(protected)
        )


if __name__ == "__main__":
    unittest.main()
