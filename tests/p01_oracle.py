"""Frozen P01 oracle reader and comparator.

This module must not import the target implementation. It recomputes the
expected values from the frozen fixture bytes using the published semantics,
so a fixture edit or a target change cannot change the verdict together.
"""
from __future__ import annotations

import json
from pathlib import Path

FIXTURE = Path(__file__).resolve().parent / "fixtures" / "p01" / "acceptance.json"


def load_fixture(path=FIXTURE):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def expected_counts(data: bytes) -> tuple[int, int]:
    text = data.decode("utf-8", errors="strict")
    text = text.replace("\r\n", "\n")
    if "\r" in text:
        raise ValueError("unsupported line ending")
    if text == "":
        return 0, 0
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    return len(lines), sum(1 for line in lines if line.strip())


def sanity(path=FIXTURE) -> dict:
    fixture = load_fixture(path)
    cases = fixture["cases"]
    ids = [c["id"] for c in cases]
    if not cases or len(set(ids)) != len(ids):
        raise ValueError("missing or duplicate fixture case")
    for case in cases:
        observed = expected_counts(bytes.fromhex(case["bytes_hex"]))
        if observed != (case["lines"], case["nonblank"]):
            raise ValueError("fixture oracle mismatch: " + case["id"])
    negatives = {n["id"] for n in fixture["negative_cases"]}
    required = {"invalid-utf8", "path-escape", "symlink", "unauthorized-file",
                "directory", "non-trigger", "network-or-write-request", "bare-cr"}
    if not required <= negatives:
        raise ValueError("fixture missing negative classes: " + ",".join(sorted(required - negatives)))
    return {"cases": len(cases), "negatives": len(negatives), "status": "PASS"}