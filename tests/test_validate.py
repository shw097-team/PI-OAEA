"""T03 machine-contract regression: positive and hard-negative validator cases."""
from __future__ import annotations

import copy
import json
from datetime import datetime, timedelta, timezone


def recent(minutes=1):
    return (datetime.now(timezone.utc) - timedelta(minutes=minutes)).isoformat(timespec='seconds')
import shutil
import tempfile
import unittest
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.validate import (  # noqa: E402
    Hold, Invalid, check_admission, check_baseline, check_handoff, check_package, check_result,
)

REPO = Path(__file__).resolve().parents[1]
BASELINE = REPO / "tests/fixtures/baseline/p01-file-stats.json"
RUN = REPO / "delivery/runs/run-2026-12-04-p01/run.json"
POLICY = REPO / "delivery/policy/owner-policy-p01.json"


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


class Tmp:
    def __init__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def write(self, name, doc):
        p = self.root / name
        p.write_text(json.dumps(doc), encoding="utf-8")
        return p

    def close(self):
        self.tmp.cleanup()


class BaselineCases(unittest.TestCase):
    def setUp(self):
        self.t = Tmp()
        self.addCleanup(self.t.close)

    def mutate(self, fn):
        doc = load(BASELINE)
        fn(doc)
        return self.t.write("baseline.json", doc)

    def test_valid(self):
        subject, findings = check_baseline(BASELINE, REPO)
        self.assertEqual(subject["requirements"], 8)
        self.assertEqual(findings, [])

    def test_duplicate_id(self):
        p = self.mutate(lambda d: d["requirements"].append(copy.deepcopy(d["requirements"][0])))
        with self.assertRaises(Invalid):
            check_baseline(p, REPO)

    def test_orphan_trace(self):
        p = self.mutate(lambda d: d["trace"].append({"from_ref": "REQ-099", "to_ref": "ACC-001", "relation": "verifies"}))
        with self.assertRaises(Invalid):
            check_baseline(p, REPO)

    def test_edge_count_only(self):
        def drop_verify(d):
            d["trace"] = [x for x in d["trace"] if x["from_ref"] != "REQ-004"]
        p = self.mutate(drop_verify)
        with self.assertRaises(Invalid):
            check_baseline(p, REPO)

    def test_missing_acceptance_link(self):
        p = self.mutate(lambda d: d["requirements"][0]["acceptance_ids"].clear())
        with self.assertRaises(Invalid):
            check_baseline(p, REPO)

    def test_fake_na(self):
        def make_na(d):
            d["requirements"][0]["applicability"] = "NOT_APPLICABLE"
            d["requirements"][0]["disposition"] = "NA_APPROVED"
        p = self.mutate(make_na)
        with self.assertRaises(Invalid):
            check_baseline(p, REPO)

    def test_source_hash_tamper(self):
        p = self.mutate(lambda d: d["sources"][0].__setitem__("sha256", "1" * 64))
        with self.assertRaises(Invalid):
            check_baseline(p, REPO)

    def test_blocking_finding(self):
        def block(d):
            d["open_findings"][0]["blocking"] = True
            d["open_findings"][0]["status"] = "OPEN"
        p = self.mutate(block)
        with self.assertRaises(Hold):
            check_baseline(p, REPO)


class HandoffCases(unittest.TestCase):
    def setUp(self):
        self.t = Tmp()
        self.addCleanup(self.t.close)
        import hashlib
        self.baseline_sha = hashlib.sha256(BASELINE.read_bytes()).hexdigest()

    def base(self):
        doc = load(RUN)
        doc["reviews"] = [
            review_record(self.baseline_sha, reviewed_at=recent(2)),
            review_record(self.baseline_sha, review_kind="CONTRACT", reviewed_at=recent(1)),
        ]
        doc["state"] = "PREDEV_READY"
        return doc

    def write(self, doc):
        return self.t.write("run.json", doc)

    def test_pi_to_oaea(self):
        subject, _ = check_handoff(self.write(self.base()), "pi-to-oaea", REPO)
        self.assertEqual(subject["stage"], "pi-to-oaea")

    def test_oaea_to_executor(self):
        subject, _ = check_handoff(self.write(self.base()), "oaea-to-executor", REPO)
        self.assertEqual(subject["subject_id"], "p01-file-stats")

    def test_stale_pi_review(self):
        doc = self.base()
        doc["reviews"][0]["baseline_ref"]["sha256"] = "2" * 64
        with self.assertRaises(Invalid):
            check_handoff(self.write(doc), "pi-to-oaea", REPO)

    def test_orsp_drops_requirement(self):
        doc = self.base()
        doc["orsp"]["requirement_ids"].remove("REQ-004")
        doc["orsp"]["acceptance_ids"].remove("ACC-004")
        with self.assertRaises(Invalid):
            check_handoff(self.write(doc), "oaea-to-executor", REPO)

    def test_acceptance_mutation(self):
        doc = self.base()
        doc["orsp"]["acceptance_ids"].remove("ACC-004")
        with self.assertRaises(Invalid):
            check_handoff(self.write(doc), "oaea-to-executor", REPO)

    def test_fabricated_head(self):
        doc = self.base()
        doc["context"] = {"kind": "repo", "root_ref": str(REPO), "head": "0" * 40, "dirty": False,
                          "tools": [{"name": "python", "version": "3.11.9"}],
                          "observed_at": "2026-12-03T16:00:00Z", "permissions": []}
        with self.assertRaises(Invalid):
            check_handoff(self.write(doc), "oaea-to-executor", REPO)

    def test_stale_head(self):
        doc = self.base()
        doc["context"] = {"kind": "repo", "root_ref": str(REPO), "head": "1" * 40, "dirty": False,
                          "tools": [{"name": "python", "version": "3.11.9"}],
                          "observed_at": "2026-12-03T16:00:00Z", "permissions": []}
        with self.assertRaises(Hold):
            check_handoff(self.write(doc), "oaea-to-executor", REPO)


class AdmissionCases(unittest.TestCase):
    def setUp(self):
        self.t = Tmp()
        self.addCleanup(self.t.close)

    def test_valid_with_ceiling_finding(self):
        subject, findings = check_admission(RUN, POLICY, REPO)
        self.assertTrue(any(f["code"] == "admission_not_independent" for f in findings))

    def test_missing_admission(self):
        doc = load(RUN)
        doc["admission"] = None
        p = self.t.write("run.json", doc)
        with self.assertRaises(Hold):
            check_admission(p, POLICY, REPO)

    def test_expired_policy(self):
        doc = load(POLICY)
        doc["expires_at"] = "2026-01-01T00:00:00Z"
        p = self.t.write("policy.json", doc)
        with self.assertRaises(Invalid):
            check_admission(RUN, p, REPO)

    def test_scope_too_narrow(self):
        doc = load(RUN)
        doc["plan"]["scope"].append("outside-scope")
        p = self.t.write("run.json", doc)
        with self.assertRaises(Invalid):
            check_admission(p, POLICY, REPO)

    def test_policy_swap(self):
        doc = load(POLICY)
        doc["policy_id"] = "POL-OTHER"
        p = self.t.write("policy.json", doc)
        with self.assertRaises(Invalid):
            check_admission(RUN, p, REPO)


QUALIFICATION = {
    "isolation": "CONTEXT_ISOLATED",
    "views": {"outcome_value": "PASS", "requirements": "PASS", "implementation_quality": "PASS",
              "governance": "PASS", "evidence_integrity": "PASS"},
    "verdict": "VERIFIED",
    "reviewer_ref": "delivery/evidence/t05-p01/reviews/result-review.md",
}


class ResultCases(unittest.TestCase):
    def setUp(self):
        self.t = Tmp()
        self.addCleanup(self.t.close)

    def prepared(self, **overrides):
        doc = load(RUN)
        doc["qualification"] = copy.deepcopy(QUALIFICATION)
        doc["claim"] = "VERIFIED_SCOPED"
        doc["state"] = "VERIFIED"
        for key, value in overrides.items():
            doc[key] = value
        return self.t.write("run.json", doc)

    def test_valid(self):
        subject, _ = check_result(self.prepared(), REPO)
        self.assertEqual(subject["verdict"], "VERIFIED")

    def test_unverified_not_admitted(self):
        doc = load(RUN)
        doc["admission"] = None
        p = self.t.write("run.json", doc)
        with self.assertRaises(Hold):
            check_result(p, REPO)

    def test_fail_evidence(self):
        doc = load(RUN)
        doc["qualification"] = copy.deepcopy(QUALIFICATION)
        doc["claim"] = "VERIFIED_SCOPED"
        doc["evidence"][0]["result"] = "FAIL"
        p = self.t.write("run.json", doc)
        with self.assertRaises(Invalid):
            check_result(p, REPO)

    def test_missing_raw(self):
        doc = load(RUN)
        doc["qualification"] = copy.deepcopy(QUALIFICATION)
        doc["claim"] = "VERIFIED_SCOPED"
        doc["evidence"][0]["raw_ref"]["locator"] = "delivery/evidence/t05-p01/raw/missing.json"
        p = self.t.write("run.json", doc)
        with self.assertRaises(Hold):
            check_result(p, REPO)

    def test_claim_ceiling(self):
        doc = load(RUN)
        doc["qualification"] = copy.deepcopy(QUALIFICATION)
        doc["qualification"]["verdict"] = "QUALIFIED"
        doc["claim"] = "QUALIFIED_SCOPED"
        p = self.t.write("run.json", doc)
        with self.assertRaises(Invalid):
            check_result(p, REPO)

    def test_self_check_refused(self):
        doc = load(RUN)
        doc["qualification"] = copy.deepcopy(QUALIFICATION)
        doc["qualification"]["isolation"] = "SELF_CHECK"
        doc["claim"] = "VERIFIED_SCOPED"
        p = self.t.write("run.json", doc)
        with self.assertRaises(Invalid):
            check_result(p, REPO)


class PackageCases(unittest.TestCase):
    def setUp(self):
        self.t = Tmp()
        self.addCleanup(self.t.close)
        self.src = REPO / "plugins/requirements-and-design"
        shutil.copytree(self.src, self.t.root / "requirements-and-design")
        self.pkg = self.t.root / "requirements-and-design"

    def test_valid(self):
        subject, _ = check_package(self.pkg, REPO / "shared")
        self.assertEqual(subject["package"], "requirements-and-design")

    def test_drift(self):
        target = self.pkg / "references/e2e.md"
        target.write_text(target.read_text(encoding="utf-8") + "\nDRIFT\n", encoding="utf-8")
        with self.assertRaises(Invalid):
            check_package(self.pkg, REPO / "shared")

    def test_extra_asset(self):
        (self.pkg / "references/extra.txt").write_text("x", encoding="utf-8")
        with self.assertRaises(Invalid):
            check_package(self.pkg, REPO / "shared")

    def test_script_refused(self):
        (self.pkg / "references/tool.py").write_text("print(1)", encoding="utf-8")
        with self.assertRaises(Invalid):
            check_package(self.pkg, REPO / "shared")

    def test_secret_refused(self):
        (self.pkg / "references/leak.md").write_text("ghp_" + "a" * 30, encoding="utf-8")
        with self.assertRaises(Invalid):
            check_package(self.pkg, REPO / "shared")

    def test_unresolved_reference(self):
        skill = self.pkg / "skills/requirements-and-design/SKILL.md"
        skill.write_text(skill.read_text(encoding="utf-8") + "\n- `references/not-there.md`\n", encoding="utf-8")
        with self.assertRaises(Invalid):
            check_package(self.pkg, REPO / "shared")


def review_record(baseline_sha, **over):
    base = {
        "review_kind": "PI",
        "subject_ref": {"subject_id": "p01-file-stats", "artifact_type": "baseline", "version": "0.2.0",
                        "locator": "tests/fixtures/baseline/p01-file-stats.json", "sha256": baseline_sha},
        "baseline_ref": {"subject_id": "p01-file-stats", "artifact_type": "baseline", "version": "0.2.0",
                         "locator": "tests/fixtures/baseline/p01-file-stats.json", "sha256": baseline_sha},
        "reviewer_identity": "context-isolated reviewer", "isolation": "CONTEXT_ISOLATED",
        "findings": [], "verdict": "PASS",
        "receipt_refs": ["delivery/evidence/t05-p01/reviews/source-review.md"],
        "reviewed_at": "2099-01-01T00:00:00Z",
    }
    base.update(over)
    return base


class ReviewGateCases(unittest.TestCase):
    def setUp(self):
        self.t = Tmp()
        self.addCleanup(self.t.close)
        self.baseline_sha = load(BASELINE) and __import__("hashlib").sha256(BASELINE.read_bytes()).hexdigest()

    def run_with(self, review):
        doc = load(RUN)
        doc["reviews"] = [review]
        p = self.t.write("run.json", doc)
        return p

    def test_missing_receipt(self):
        p = self.run_with(review_record(self.baseline_sha, receipt_refs=["delivery/evidence/t05-p01/reviews/none.md"],
                                        reviewed_at=recent(2)))
        with self.assertRaises(Hold):
            check_handoff(p, "pi-to-oaea", REPO)

    def test_placeholder_identity(self):
        p = self.run_with(review_record(self.baseline_sha, reviewer_identity="placeholder until review returns",
                                        reviewed_at=recent(2)))
        with self.assertRaises(Invalid):
            check_handoff(p, "pi-to-oaea", REPO)

    def test_predates_baseline(self):
        p = self.run_with(review_record(self.baseline_sha, reviewed_at="2026-12-01T00:00:00Z"))
        with self.assertRaises(Invalid):
            check_handoff(p, "pi-to-oaea", REPO)

    def test_future_review(self):
        p = self.run_with(review_record(self.baseline_sha, reviewed_at="2099-01-01T00:00:00Z"))
        with self.assertRaises(Invalid):
            check_handoff(p, "pi-to-oaea", REPO)

    def test_valid_review(self):
        p = self.run_with(review_record(self.baseline_sha, reviewed_at=recent(2)))
        subject, _ = check_handoff(p, "pi-to-oaea", REPO)
        self.assertEqual(subject["stage"], "pi-to-oaea")


class CandidateManifestCases(unittest.TestCase):
    def setUp(self):
        self.t = Tmp()
        self.addCleanup(self.t.close)

    def test_manifest_drift(self):
        doc = load(RUN)
        doc["qualification"] = copy.deepcopy(QUALIFICATION)
        doc["claim"] = "VERIFIED_SCOPED"
        cand = load(REPO / "delivery/evidence/t05-p01/candidate-v1.json")
        cand["files"][0]["sha256"] = "0" * 64
        p = self.t.write("candidate.json", cand)
        from tools.validate import digest_file
        doc["candidate_ref"] = {"subject_id": "p01-file-stats", "artifact_type": "candidate", "version": "1",
                                "locator": "candidate.json", "sha256": digest_file(p)}
        run = self.t.write("run.json", doc)
        with self.assertRaises(Invalid):
            check_result(run, self.t.root)


if __name__ == "__main__":
    unittest.main()