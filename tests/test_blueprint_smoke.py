"""Synthetic integrity smoke checks; NOT the full TST-01..36 qualification suite."""
import hashlib
import tempfile
import unittest
from pathlib import Path
from tools.validate import check_manifest, verify_ref, read_json, Hold, Invalid


class IntegritySmoke(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "a.md").write_bytes(b"frozen\n")
        self.ref = {"locator": "a.md", "sha256": hashlib.sha256(b"frozen\n").hexdigest()}

    def test_valid(self):
        self.assertEqual(check_manifest(self.root, {"files": [self.ref]}, ["a.md"]), 1)

    def test_stale(self):
        (self.root / "a.md").write_bytes(b"changed\n")
        with self.assertRaises(Invalid):
            verify_ref(self.root, self.ref)

    def test_escape(self):
        for path in ("../a.md", "/a.md", "C:/a.md", "a/../a.md", "a\\b"):
            with self.subTest(path=path), self.assertRaises(Invalid):
                verify_ref(self.root, dict(self.ref, locator=path))

    def test_missing(self):
        with self.assertRaises(Hold):
            verify_ref(self.root, dict(self.ref, locator="missing.md"))

    def test_empty(self):
        with self.assertRaises(Invalid):
            check_manifest(self.root, {"files": []}, ["a.md"])

    def test_duplicate(self):
        with self.assertRaises(Invalid):
            check_manifest(self.root, {"files": [self.ref, self.ref]}, ["a.md"])

    def test_missing_expected(self):
        with self.assertRaises(Invalid):
            check_manifest(self.root, {"files": [self.ref]}, ["a.md", "b.md"])

    def test_no_denominator(self):
        with self.assertRaises(Hold):
            check_manifest(self.root, {"files": [self.ref]}, [])

    def test_duplicate_json(self):
        p = self.root / "dup.json"
        p.write_text('{"key":1,"key":2}', encoding="utf-8")
        with self.assertRaises(Invalid):
            read_json(p)

    def test_symlink(self):
        p = self.root / "link.md"
        try:
            p.symlink_to(self.root / "a.md")
        except (OSError, NotImplementedError):
            self.skipTest("symlink unavailable; record platform limitation")
        with self.assertRaises(Invalid):
            verify_ref(self.root, dict(self.ref, locator="link.md"))


if __name__ == "__main__":
    unittest.main()