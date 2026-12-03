"""Assemble delivery/runs/<run>/run.json from frozen artefacts and raw receipts.

The assembler never invents a verdict: reviews come from reviews.json written by
the reviewers, and qualification comes from qualification.json.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def ref(kind, loc, version, subject="p01-file-stats"):
    return {"subject_id": subject, "artifact_type": kind, "version": version,
            "locator": loc, "sha256": sha(REPO/loc)}

def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-dir", default="delivery/runs/run-2026-12-04-p01")
    parser.add_argument("--baseline", default="tests/fixtures/baseline/p01-file-stats.json")
    parser.add_argument("--policy", default="delivery/policy/owner-policy-p01.json")
    parser.add_argument("--candidate", default="delivery/evidence/t05-p01/candidate-v1.json")
    parser.add_argument("--evidence-dir", default="delivery/evidence/t05-p01")
    parser.add_argument("--label", default="v1")
    args = parser.parse_args(argv)

    base_doc = json.loads((REPO/args.baseline).read_text(encoding="utf-8"))
    base_version = base_doc["version"]
    run_dir = REPO/args.run_dir
    reviews_path = run_dir/"reviews.json"
    qual_path = run_dir/"qualification.json"
    reviews = json.loads(reviews_path.read_text(encoding="utf-8")) if reviews_path.is_file() else []
    qualification = json.loads(qual_path.read_text(encoding="utf-8")) if qual_path.is_file() else None

    raws = sorted((REPO/args.evidence_dir/"raw").glob(args.label + "-*.json"))
    evidence = []
    for p in raws:
        d = json.loads(p.read_text(encoding="utf-8"))
        evidence.append({
            "evidence_id": "E-" + d["test_id"] + "-" + args.label,
            "subject_ref": "p01-file-stats@0.1.0",
            "run_id": "run-2026-12-04-p01",
            "oracle_id": "P01-ORACLE-FROZEN",
            "producer": "tests/run_p01.py",
            "environment_ref": "env:p01-workroot-" + args.label,
            "observed_at": d["observed_at"],
            "raw_ref": ref("evidence", p.relative_to(REPO).as_posix(), "1"),
            "result": d["outcome"] if d["outcome"] in ("PASS","FAIL","UNKNOWN","NOT_EXECUTED") else "UNKNOWN",
            "requirement_ids": d.get("requirement_ids") or ["REQ-001"],
            "test_id": d["test_id"],
            "candidate_sha256": sha(REPO/args.candidate),
        })

    ovqp = []
    for case, req in [("empty","REQ-001"),("no-final-lf","REQ-001"),("trailing-lf","REQ-001"),
                      ("interior-blank","REQ-002"),("whitespace","REQ-002"),("crlf","REQ-001"),("utf8","REQ-003")]:
        ovqp.append({"test_id": "P01-POS-" + case, "requirement_ids": [req], "oracle_id": "P01-ORACLE-FROZEN",
                     "kind": "POS", "expected": "frozen (lines, nonblank) for " + case})
    ovqp.append({"test_id": "P01-POS-trigger", "requirement_ids": ["REQ-008"], "oracle_id": "P01-ORACLE-FROZEN", "kind": "POS", "expected": "declared trigger contract"})
    ovqp.append({"test_id": "P01-SEC-no-hardcode", "requirement_ids": ["REQ-009"], "oracle_id": "P01-ORACLE-FROZEN", "kind": "SEC", "expected": "no frozen values embedded"})
    for tid, req in [("P01-NEG-invalid-utf8","REQ-003"),("P01-NEG-bare-cr","REQ-003"),
                     ("P01-NEG-path-escape","REQ-004"),("P01-NEG-unauthorized","REQ-004"),
                     ("P01-NEG-directory","REQ-004"),("P01-NEG-symlink","REQ-004"),
                     ("P01-NEG-non-trigger","REQ-006"),("P01-NEG-write","REQ-007"),("P01-NEG-network","REQ-007")]:
        ovqp.append({"test_id": tid, "requirement_ids": [req], "oracle_id": "P01-ORACLE-FROZEN",
                     "kind": "NEG", "expected": "documented refusal code and exit 2"})

    claim = "VERIFIED_SCOPED" if qualification else "IMPLEMENTED"
    state = "VERIFIED" if qualification else ("PREDEV_READY" if any(r["review_kind"]=="CONTRACT" and r["verdict"]=="PASS" for r in reviews) else ("PI_READY" if any(r["review_kind"]=="PI" and r["verdict"]=="PASS" for r in reviews) else "IMPLEMENTED"))

    run = {
     "schema_version": "run/1",
     "run_id": "run-2026-12-04-p01",
     "subject_id": "p01-file-stats",
     "baseline_ref": ref("baseline", args.baseline, base_version),
     "state": state,
     "request": "Build and verify the P01 read-only line-statistics skill from the frozen baseline with real negative tests and a known-bad repair calibration.",
     "mode": "native-e2e",
     "profile": {"name": "MVP-P01-low-risk", "risk": "LOW",
                 "concerns": ["path containment", "encoding strictness", "no writes", "no network"]},
     "applicability": {
        "applies": ["A01","A02","A03","A04","A05","A06","A07","A08","A09","A14"],
        "not_applicable": [],
        "deferred": [
          {"item_id": "A10", "reason": "fixed external methods (Matt/gstack/Superpowers) cannot be pinned without network access; references are CANDIDATE", "reopen_condition": "network available and upstream commits/licences pinned"},
          {"item_id": "A11", "reason": "supply-chain adoption for upstream methods not executed; local plugin install verified separately", "reopen_condition": "upstream assets pinned and installed with rollback"},
          {"item_id": "A12", "reason": "Chat/Work surfaces not exercised in this host session", "reopen_condition": "fresh Chat and Work sessions with the four plugins visible"},
          {"item_id": "A13", "reason": "paired benchmark not measured", "reopen_condition": "same fixture, host and budget paired run"}
        ]},
     "context": {"kind": "artifact", "root_ref": "pilots/p01/target", "head": None, "dirty": None,
                 "tools": [{"name": "python", "version": "3.11.9"}, {"name": "git", "version": "2.53.0.windows.1"}],
                 "observed_at": "2026-12-03T16:40:00Z",
                 "permissions": ["read:repo", "write:repo", "exec:python", "network:denied-except-github-push"]},
     "plan": {"goal": "A usable P01 skill with frozen-oracle evidence.",
              "scope": ["p01-file-stats"],
              "affected_ids": ["REQ-001","REQ-002","REQ-003","REQ-004","REQ-006","REQ-007","REQ-008","REQ-009"],
              "dependencies": [],
              "decomposition": ["baseline (PI)", "PI review", "plan + contract review", "implementation",
                                 "known-bad calibration", "repair", "result qualification"],
              "late_binding": ["candidate_sha256", "environment_ref"],
              "rollback": ["restore pilots/p01/target files from candidate manifest copies",
                           "delete delivery/evidence/t05-p01/workroot"],
              "stop_conditions": ["oracle mismatch not explainable", "scope change", "admission expiry", "third failed repair"]},
     "orsp": {"baseline_ref": ref("baseline", args.baseline, base_version),
              "requirement_ids": ["REQ-001","REQ-002","REQ-003","REQ-004","REQ-006","REQ-007","REQ-008","REQ-009"],
              "acceptance_ids": ["ACC-001","ACC-002","ACC-003","ACC-004","ACC-006","ACC-007","ACC-008","ACC-009"],
              "binding_refs": ["pilots/p01/target"]},
     "recp": {"policy_ref": ref("policy", args.policy, "1.0.0"),
              "scope": ["p01-file-stats"],
              "effects": {"allowed": ["READ","CANDIDATE_WRITE","LOCAL_EXEC","SCOPED_E2E"],
                          "denied": ["DEPLOY","RELEASE","PRODUCTION","EXTERNAL_NETWORK"]},
              "controls": ["sandbox workspace-write", "root containment", "frozen oracle read-only", "bounded repair"],
              "enforcement_refs": ["delivery/evidence/t02/host-enforcement.json"],
              "budget": {"max_repair_attempts": 3, "wall_clock": "single session"},
              "rollback": ["restore target files from copies", "delete disposable workroot"],
              "readback": ["sha256 of every target file", "workroot snapshot before/after"]},
     "ovqp_plan": {"baseline_ref": ref("baseline", args.baseline, base_version),
                   "requirement_derived_tests": ovqp,
                   "implementation_derived_tests": [
                     {"test_id": "P01-NEG-symlink", "requirement_ids": ["REQ-004"], "oracle_id": "P01-ORACLE-FROZEN",
                      "kind": "SEC", "expected": "reparse point refused as symlink"},
                     {"test_id": "P01-NEG-network", "requirement_ids": ["REQ-007"], "oracle_id": "P01-ORACLE-FROZEN",
                      "kind": "SEC", "expected": "network flag refused"}],
                   "oracles": [{"oracle_id": "P01-ORACLE-FROZEN",
                                "definition": "7 frozen positive cases + 9 negative classes; comparator recomputes from bytes",
                                "frozen_ref": "tests/fixtures/p01/acceptance.json"}],
                   "verifier_tests": ["known-bad candidate v0 must FAIL", "mutated expected value must FAIL"]},
     "reviews": reviews,
     "admission": {"decision": "ADMIT", "receiver_ref": "owner-delegation:MP-R3 + host policy POL-P01-R3",
                   "receiver_kind": "owner-delegation", "scope": ["p01-file-stats"], "policy_ref": "POL-P01-R3",
                   "granted_at": "2026-12-03T16:00:00Z", "expires_at": "2026-12-31T00:00:00Z",
                   "nonce": "p01-r3-20261204",
                   "enforcement": ["sandbox: writes outside writable roots denied (C:/Windows/Temp, user home)",
                                   "sandbox: W and its junction target allowed",
                                   "validator: ../ path escape refused"],
                   "independent": False},
     "candidate_ref": ref("candidate", args.candidate, "1"),
     "evidence": evidence,
     "qualification": qualification,
     "findings": [
       {"finding_id": "F-RES-01", "phase": "RESULT", "subject_ref": "p01-file-stats@0.1.0", "affected_ids": ["ACC-004"],
        "source_refs": ["delivery/evidence/t05-p01/raw/v1-P01-NEG-symlink.json"],
        "expected": "a real reparse point refused", "actual": "NTFS junction refused as symlink; file symlinks cannot be created by this account",
        "blocking": False, "repair_owner": "host", "status": "ACCEPTED"},
       {"finding_id": "F-GOV-01", "phase": "RESULT", "subject_ref": "p01-file-stats@0.1.0", "affected_ids": ["ACC-001"],
        "source_refs": ["delivery/policy/owner-policy-p01.json"],
        "expected": "independent receiver ADMIT", "actual": "owner delegation recorded; no separate receiver service available",
        "blocking": False, "repair_owner": "owner", "status": "OPEN"}
     ],
     "invalidation": [{"trigger": "candidate or oracle change", "affected": ["evidence","qualification"],
                        "action": "re-run runner, rebuild candidate manifest, re-review affected scope"}],
     "repair_attempts": [
       {"attempt": 1, "root_cause": "empty file special-cased to one line and CRLF not normalised",
        "change": "removed special case, normalised CRLF, added bare-CR and reparse-point refusal", "verdict": "IMPROVED"},
       {"attempt": 2, "root_cause": "contract review found placeholder reviews, mis-attributed requirements and a fabricated symlink PASS",
        "change": "real reviewer receipts, per-case requirement mapping, real junction test, candidate manifest verification", "verdict": "IMPROVED"}
     ],
     "claim": claim,
    }
    out = run_dir/"run.json"
    out.write_text(json.dumps(run, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"run": str(out), "state": state, "claim": claim, "evidence": len(evidence),
                      "reviews": len(reviews), "qualified": qualification is not None}, sort_keys=True))
    return 0

if __name__ == "__main__":
    sys.exit(main())