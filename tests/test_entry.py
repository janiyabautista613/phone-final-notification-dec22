# SPDX-License-Identifier: MIT
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import LINE, MAX_CHARS, validate, write_entry


class EntryGateTests(unittest.TestCase):
    def test_line_within_gate(self):
        self.assertGreaterEqual(len(LINE), 1)
        self.assertLessEqual(len(LINE), MAX_CHARS)
        self.assertEqual(len(LINE), 117)

    def test_line_is_one_sentence(self):
        self.assertTrue(LINE.endswith("."))
        self.assertEqual(LINE.count("."), 1)
        self.assertNotIn("\n", LINE)

    def test_line_is_phone_at_three_percent(self):
        self.assertIn("3%", LINE)
        self.assertIn("final notification", LINE)
        self.assertIn("screen time", LINE)

    def test_validate_accepts_line(self):
        self.assertEqual(validate(LINE), LINE)

    def test_validate_rejects_overlong(self):
        with self.assertRaises(ValueError):
            validate("x" * (MAX_CHARS + 1))

    def test_validate_rejects_blank_and_multiline(self):
        with self.assertRaises(ValueError):
            validate("   ")
        with self.assertRaises(ValueError):
            validate("one\ntwo")

    def test_write_entry_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "nested", "entry.txt")
            written = write_entry(path)
            with open(path, encoding="utf-8") as handle:
                content = handle.read()
        self.assertEqual(written, LINE)
        self.assertEqual(content, LINE + "\n")
        self.assertLessEqual(len(content.strip()), MAX_CHARS)


if __name__ == "__main__":
    unittest.main()
