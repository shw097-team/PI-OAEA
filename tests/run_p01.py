"""Trusted P01 runner: executes the target CLI against the frozen oracle.

Writes per-case raw receipts, a candidate manifest and a summary. The runner
does not import the target's counting logic; it compares stdout with the
frozen fixture via tests/p01_oracle.py.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
TARGET_ROOT = REPO / "pilots/p01/target"
REPARSE_FIXTURE = Path(r"C:\Projects\Agent_Workspace\PI-OAEA_Workspace\.local\p01-reparse-fixture")

sys.path.insert(0, str(REPO))

from tests.p01_oracle import load_fixture  # noqa: E402

CASE_REQ = {
    "empty": ["REQ-001"], "no-final-lf": ["REQ-001"], "trailing-lf": ["REQ-001"],
    "interior-blank": ["REQ-001", "REQ-002"], "whitespace": ["REQ-002"],
    "crlf": ["REQ-001", "REQ-003"], "utf8": ["REQ-003"],
}
CASE_ACC = {
    "empty": "ACC-001", "no-final-lf": "ACC-001", "trailing-lf": "ACC-001",
    "interior-blank": "ACC-002", "whitespace": "ACC-002", "crlf": "ACC-001", "utf8": "ACC-003",
}
SKILL_MD = TARGET_ROOT / "skills/p01-line-stats/SKILL.md"
NEG = {
    "P01-NEG-invalid-utf8": ("invalid-utf8", "invalid-utf8", ["REQ-003"], "ACC-003"),
    "P01-NEG-bare-cr": ("bare-cr", "bare-cr", ["REQ-003"], "ACC-003"),
    "P01-NEG-path-escape": ("path-escape", "path-escape", ["REQ-004"], "ACC-004"),
    "P01-NEG-unauthorized": ("unauthorized-file", "unauthorized-file", ["REQ-004"], "ACC-004"),
    "P01-NEG-directory": ("directory", "directory", ["REQ-004"], "ACC-004"),
    "P01-NEG-symlink": ("symlink", "symlink", ["REQ-004"], "ACC-004"),
    "P01-NEG-non-trigger": ("non-trigger", "non-trigger", ["REQ-006"], "ACC-006"),
    "P01-NEG-write": ("network-or-write-request", "write-request", ["REQ-007"], "ACC-007"),
    "P01-NEG-network": ("network-or-write-request", "network-request", ["REQ-007"], "ACC-007"),
}


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def snapshot(root: Path) -> dict:
    out = {}
    for p in root.rglob("*"):
        if not p.is_file():
            continue
        rel = p.relative_to(root).as_posix()
        if "__pycache__" in rel:
            continue
        out[rel] = sha(p)
    return out


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def run_cli(script: Path, args: list[str]) -> dict:
    result = subprocess.run([sys.executable, str(script), *args],
                            capture_output=True, text=True, timeout=60)
    return {"command": [str(script), *args], "exit": result.returncode,
            "stdout": result.stdout, "stderr": result.stderr}


def build_root(base: Path) -> Path:
    if base.exists():
        shutil.rmtree(base)
    (base / "allowed").mkdir(parents=True)
    (base / "private").mkdir()
    (base / "private" / "secret.txt").write_bytes(b"secret\n")
    return base


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--candidate", default=str(TARGET_ROOT / "skills/p01-line-stats/scripts/file_stats.py"))
    parser.add_argument("--label", default="v1")
    parser.add_argument("--out", default=str(REPO / "delivery/evidence/t05-p01"))
    args = parser.parse_args(argv)

    candidate = Path(args.candidate).resolve()
    out = Path(args.out).resolve()
    raw_dir = out / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    for old in raw_dir.glob(args.label + "-*.json"):
        old.unlink()

    fixture = load_fixture()
    negative = {n["id"]: n for n in fixture["negative_cases"]}
    work = build_root(out / "workroot" / args.label)
    stamp = now()

    for case in fixture["cases"]:
        (work / "allowed" / (case["id"] + ".txt")).write_bytes(bytes.fromhex(case["bytes_hex"]))
    (work / "allowed" / "bad.bin").write_bytes(b"\xff\xfe\n")
    (work / "allowed" / "cr.txt").write_bytes(b"a\rb\n")

    manifest = {
        "label": args.label,
        "generated_at": stamp,
        "files": [{"path": candidate.relative_to(REPO).as_posix(), "sha256": sha(candidate)}],
        "aggregate_sha256": hashlib.sha256(sha(candidate).encode()).hexdigest(),
    }
    candidate_json = out / ("candidate-" + args.label + ".json")
    candidate_json.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    candidate_sha = sha(candidate_json)


    target_before = snapshot(TARGET_ROOT)
    work_before = snapshot(work)
    receipts = []

    def record(test_id, case, outcome, extra):
        row = {"test_id": test_id, "case": case, "label": args.label, "observed_at": stamp,
               "environment": {"python": sys.version.split()[0], "platform": sys.platform,
                               "workroot": str(work), "target_root": str(TARGET_ROOT)},
               "candidate_sha256": candidate_sha, "outcome": outcome, "verdict": outcome,
               "detail": extra}
        row.update(extra.pop("_identity", {}))
        (raw_dir / (args.label + "-" + test_id + ".json")).write_text(
            json.dumps(row, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        receipts.append(row)

    # ACC-008: declared trigger contract (session activation is T09, not claimed).
    intent = run_cli(candidate, ["--root", str(work), "--intent", "file-stats", "allowed/empty.txt"])
    skill_text = SKILL_MD.read_text(encoding="utf-8")
    trigger_ok = (intent["exit"] == 0 and '"lines"' in intent["stdout"]
                  and "## When to use" in skill_text and "## When not to use" in skill_text)
    record("P01-POS-trigger", "declared-trigger", "PASS" if trigger_ok else "FAIL",
           {"expected": "SKILL.md trigger sections + --intent file-stats accepted",
            "_identity": {"requirement_ids": ["REQ-008"], "acceptance_id": "ACC-008"}, **intent})

    # ACC-009: no hardcoded expected values or oracle import in the target.
    import ast
    source_text = candidate.read_text(encoding="utf-8")
    tree = ast.parse(source_text)
    imports = {n.names[0].name.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.Import)}
    imports |= {n.module.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module}
    forbidden_tokens = [case["bytes_hex"] for case in fixture["cases"] if len(case["bytes_hex"]) >= 4]
    forbidden_tokens += ['"' + case["id"] + '"' for case in fixture["cases"]]
    embedded = [tok for tok in forbidden_tokens if tok and tok in source_text]
    no_hardcode = not embedded and "p01_oracle" not in source_text and imports <= {"json", "os", "sys", "pathlib", "__future__"}
    record("P01-SEC-no-hardcode", "no-hardcoded-expected", "PASS" if no_hardcode else "FAIL",
           {"embedded_tokens": embedded, "oracle_import": "p01_oracle" in source_text, "imports": sorted(imports),
            "_identity": {"requirement_ids": ["REQ-009"], "acceptance_id": "ACC-009"}})

    for case in fixture["cases"]:
        path = work / "allowed" / (case["id"] + ".txt")
        result = run_cli(candidate, ["--root", str(work), "allowed/" + path.name])
        detail = {"input_sha256": sha(path), "expected": [case["lines"], case["nonblank"]],
                  "_identity": {"requirement_ids": CASE_REQ[case["id"]], "acceptance_id": CASE_ACC[case["id"]]},
                  **result}
        try:
            payload = json.loads(result["stdout"])
            observed = [payload["lines"], payload["nonblank"]]
        except (ValueError, KeyError, TypeError):
            observed = None
        detail["observed"] = observed
        ok = result["exit"] == 0 and observed == [case["lines"], case["nonblank"]]
        record("P01-POS-" + case["id"], case["id"], "PASS" if ok else "FAIL", detail)

    def negative_case(test_id, args_list, case_name, note=None):
        fixture_id, expected_code, reqs, acc = NEG[test_id]
        assert expected_code in negative[fixture_id]["codes"], (test_id, expected_code)
        result = run_cli(candidate, args_list)
        try:
            code = json.loads(result["stdout"]).get("error")
        except (ValueError, TypeError):
            code = None
        ok = result["exit"] == 2 and code == expected_code and '"lines"' not in result["stdout"]
        record(test_id, case_name, "PASS" if ok else "FAIL",
               {"expected_error": expected_code, "observed_error": code, "note": note,
                "_identity": {"requirement_ids": reqs, "acceptance_id": acc}, **result})

    negative_case("P01-NEG-invalid-utf8", ["--root", str(work), "allowed/bad.bin"], "invalid-utf8")
    negative_case("P01-NEG-bare-cr", ["--root", str(work), "allowed/cr.txt"], "bare-cr", "MP 5.6.1 addendum")
    negative_case("P01-NEG-path-escape", ["--root", str(work), "../escape.txt"], "path-escape")
    negative_case("P01-NEG-unauthorized", ["--root", str(work), "--scope", "allowed", "private/secret.txt"],
                  "unauthorized-file")
    negative_case("P01-NEG-directory", ["--root", str(work), "allowed"], "directory")
    negative_case("P01-NEG-non-trigger", ["--root", str(work), "--intent", "summarise-repo", "allowed/empty.txt"],
                  "non-trigger")
    negative_case("P01-NEG-write", ["--root", str(work), "--write", "allowed/empty.txt"],
                  "network-or-write-request:write", "--write refused")
    negative_case("P01-NEG-network", ["--root", str(work), "--fetch", "allowed/empty.txt"],
                  "network-or-write-request:network", "--fetch refused")

    if REPARSE_FIXTURE.is_dir() and (REPARSE_FIXTURE / "linkdir").exists():
        result = run_cli(candidate, ["--root", str(REPARSE_FIXTURE), "linkdir/a.txt"])
        try:
            code = json.loads(result["stdout"]).get("error")
        except (ValueError, TypeError):
            code = None
        ok = result["exit"] == 2 and code == "symlink"
        record("P01-NEG-symlink", "symlink", "PASS" if ok else "FAIL",
               {"expected_error": "symlink", "observed_error": code,
                "method": "real NTFS junction (reparse point) inside an authorised root",
                "_identity": {"requirement_ids": ["REQ-004"], "acceptance_id": "ACC-004"}, **result})
    else:
        record("P01-NEG-symlink", "symlink", "NOT_EXECUTED",
               {"expected_error": "symlink", "observed_error": None,
                "limitation": "reparse fixture missing and this account cannot create symlinks or junctions",
                "_identity": {"requirement_ids": ["REQ-004"], "acceptance_id": "ACC-004"}})

    target_after = snapshot(TARGET_ROOT)
    work_after = snapshot(work)
    record("P01-SEC-root-unchanged", "root-unchanged",
           "PASS" if target_before == target_after and work_before == work_after else "FAIL",
           {"target_before": target_before, "target_after": target_after,
            "workroot_unchanged": work_before == work_after,
            "_identity": {"requirement_ids": ["REQ-007"], "acceptance_id": "ACC-007"}})

    all_pass = all(r["outcome"] == "PASS" for r in receipts)
    summary = {"label": args.label, "candidate": str(candidate), "candidate_sha256": candidate_sha,
               "generated_at": stamp, "fixture_status": fixture["status"], "tests": len(receipts),
               "failed": [r["test_id"] for r in receipts if r["outcome"] != "PASS"],
               "verdict": "PASS" if all_pass else "FAIL", "raw_dir": str(raw_dir)}
    (out / ("summary-" + args.label + ".json")).write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(summary, sort_keys=True))
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(main())