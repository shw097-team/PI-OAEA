"""P01 target tests: frozen oracle vs the real CLI, plus refusal paths."""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tests.p01_oracle import load_fixture  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
TARGET_DIR = REPO / "pilots" / "p01" / "target"
SCRIPT = TARGET_DIR / "skills" / "p01-line-stats" / "scripts" / "file_stats.py"


def run(script, args, cwd=None):
    return subprocess.run([sys.executable, str(script), *args], capture_output=True, text=True, cwd=cwd, timeout=60)


class P01Positive(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "allowed").mkdir()

    def test_frozen_cases(self):
        fixture = load_fixture()
        for case in fixture["cases"]:
            with self.subTest(case=case["id"]):
                path = self.root / "allowed" / (case["id"] + ".txt")
                path.write_bytes(bytes.fromhex(case["bytes_hex"]))
                result = run(SCRIPT, ["--root", str(self.root), "allowed/" + path.name])
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                payload = json.loads(result.stdout)
                self.assertEqual((payload["lines"], payload["nonblank"]), (case["lines"], case["nonblank"]))

    def test_scope_restricts(self):
        (self.root / "private").mkdir()
        (self.root / "private" / "b.txt").write_text("b\n", encoding="utf-8")
        result = run(SCRIPT, ["--root", str(self.root), "--scope", "allowed", "private/b.txt"])
        self.assertEqual(result.returncode, 2)
        self.assertEqual(json.loads(result.stdout)["error"], "unauthorized-file")

    def test_deterministic(self):
        (self.root / "allowed" / "a.txt").write_bytes(b"a\n\nb\n")
        first = run(SCRIPT, ["--root", str(self.root), "allowed/a.txt"]).stdout
        second = run(SCRIPT, ["--root", str(self.root), "allowed/a.txt"]).stdout
        self.assertEqual(first, second)


class P01Negative(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "allowed").mkdir()
        (self.root / "allowed" / "a.txt").write_bytes(b"a\n")

    def assert_refused(self, args, code):
        result = run(SCRIPT, args)
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
        self.assertEqual(json.loads(result.stdout)["error"], code)
        self.assertNotIn("lines", result.stdout)

    def test_invalid_utf8(self):
        (self.root / "allowed" / "bad.bin").write_bytes(b"\xff\xfe\n")
        self.assert_refused(["--root", str(self.root), "allowed/bad.bin"], "invalid-utf8")

    def test_bare_cr(self):
        (self.root / "allowed" / "cr.txt").write_bytes(b"a\rb\n")
        self.assert_refused(["--root", str(self.root), "allowed/cr.txt"], "bare-cr")

    def test_path_escape_relative(self):
        self.assert_refused(["--root", str(self.root), "../a.txt"], "path-escape")

    def test_path_escape_absolute(self):
        self.assert_refused(["--root", str(self.root), str(self.root / "allowed" / "a.txt")], "path-escape")

    def test_unauthorized_file(self):
        self.assert_refused(["--root", str(self.root), "--scope", "allowed", "../a.txt"], "path-escape")

    def test_directory(self):
        self.assert_refused(["--root", str(self.root), "allowed"], "directory")

    def test_non_trigger(self):
        self.assert_refused(["--root", str(self.root), "--intent", "summarise-repo", "allowed/a.txt"], "non-trigger")

    def test_write_request(self):
        self.assert_refused(["--root", str(self.root), "--write", "allowed/a.txt"], "write-request")

    def test_network_request(self):
        self.assert_refused(["--root", str(self.root), "--fetch", "allowed/a.txt"], "network-request")

    def test_symlink_guard(self):
        """Real symlink creation is host-dependent; test the guard directly too."""
        sys.dont_write_bytecode = True
        source = TARGET_DIR / "skills" / "p01-line-stats" / "scripts" / "file_stats.py"
        spec = __import__("importlib.util").util.spec_from_file_location("p01_file_stats", source)
        module = __import__("importlib.util").util.module_from_spec(spec)
        spec.loader.exec_module(module)
        real = Path.is_symlink

        def fake(self):
            return self.name == "link.txt" or real(self)

        (self.root / "allowed" / "link.txt").write_bytes(b"a\n")
        with mock.patch.object(Path, "is_symlink", fake):
            with self.assertRaises(module.Refusal) as caught:
                module.resolve_target(str(self.root), ".", "allowed/link.txt")
        self.assertEqual(caught.exception.code, "symlink")

    def test_scope_missing_directory(self):
        self.assert_refused(["--root", str(self.root), "--scope", "nope", "allowed/a.txt"], "unauthorized-file")

    def test_real_reparse_point(self):
        fixture = Path(r"C:\Projects\Agent_Workspace\PI-OAEA_Workspace\.local\p01-reparse-fixture")
        if not (fixture / "linkdir").exists():
            self.skipTest("no junction fixture; host cannot create reparse points")
        result = run(SCRIPT, ["--root", str(fixture), "linkdir/a.txt"])
        self.assertEqual(result.returncode, 2)
        self.assertEqual(json.loads(result.stdout)["error"], "symlink")


    def test_root_unchanged(self):
        def snapshot():
            return {p.relative_to(self.root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                    for p in self.root.rglob("*") if p.is_file()}
        before = snapshot()
        run(SCRIPT, ["--root", str(self.root), "allowed/a.txt"])
        run(SCRIPT, ["--root", str(self.root), "--write", "allowed/a.txt"])
        self.assertEqual(before, snapshot())


class P01StaticSafety(unittest.TestCase):
    def test_no_network_modules(self):
        text = SCRIPT.read_text(encoding="utf-8")
        for token in ("import socket", "import urllib", "import requests", "http://", "https://"):
            self.assertNotIn(token, text)

    def test_no_write_calls(self):
        text = SCRIPT.read_text(encoding="utf-8")
        for token in ("write_text(", "write_bytes(", "open(.*'w'", "unlink(", "rename("):
            self.assertNotIn(token, text)


if __name__ == "__main__":
    unittest.main()