
import unittest
from unittest.mock import patch

from ai_commons.cli import read_multiline, collect_items


class TestCLI(unittest.TestCase):

    @patch("builtins.input", side_effect=[
        "First line",
        "Second line",
        "END"
    ])
    def test_read_multiline(self, mock_input):
        result = read_multiline("Enter text:")

        self.assertEqual(
            result,
            "First line\nSecond line"
        )

    @patch("builtins.input", side_effect=["END"])
    def test_read_multiline_rejects_empty(self, mock_input):
        with self.assertRaises(ValueError):
            read_multiline("Enter text:")

    @patch("builtins.input", side_effect=[
        "Agreement one",
        "Agreement two",
        ""
    ])
    def test_collect_items(self, mock_input):
        result = collect_items("Enter agreements:")

        self.assertEqual(
            result,
            ["Agreement one", "Agreement two"]
        )

    @patch("builtins.input", side_effect=[""])
    def test_collect_items_allows_empty_list(self, mock_input):
        result = collect_items("Enter agreements:")

        self.assertEqual(result, [])

    @patch("builtins.input", side_effect=[
        "  First item  ",
        "",
        "Ignored item"
    ])
    def test_collect_items_stops_at_empty_line(self, mock_input):
        result = collect_items("Enter items:")

        self.assertEqual(result, ["First item"])


if __name__ == "__main__":
    unittest.main()
