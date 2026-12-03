import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from notes_app.notes import format_note, parse_note


class NotesBaseline(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(parse_note(" n1 | First note "), {"id": "n1", "title": "First note"})

    def test_round_trip(self):
        note = {"id": "n2", "title": "Second"}
        self.assertEqual(parse_note(format_note(note)), note)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            parse_note("no-separator")
        with self.assertRaises(ValueError):
            parse_note("|title")


class NotesUpdatedAt(unittest.TestCase):
    def test_legacy_format_unchanged(self):
        self.assertEqual(format_note({"id": "n1", "title": "T"}), "n1|T")

    def test_three_field_round_trip(self):
        note = {"id": "n1", "title": "T", "updated_at": "2026-12-04T00:00:00Z"}
        encoded = format_note(note)
        self.assertEqual(encoded, "n1|T|2026-12-04T00:00:00Z")
        self.assertEqual(parse_note(encoded), note)

    def test_empty_third_field(self):
        with self.assertRaises(ValueError):
            parse_note("n1|T|")
        with self.assertRaises(ValueError):
            format_note({"id": "n1", "title": "T", "updated_at": ""})


if __name__ == "__main__":
    unittest.main()