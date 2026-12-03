"""PI-OAEA shared validator.

One local tool, no service. It checks machine facts about a candidate: schema
shape, exact references, hashes, trace closure, currentness, admission and
evidence identity. It never grants authority, never replaces a reviewer, and
never proves product outcomes.

Exit codes: 0 PASS, 1 FAIL, 2 HOLD, 3 ERROR.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath, PureWindowsPath

HEX = re.compile(r"[0-9a-f]{64}\Z")
HERE = Path(__file__).resolve().parent
SCHEMA_DIR = HERE.parent / "shared" / "schemas"

try:
    import jsonschema
    from jsonschema import Draft202012Validator
except ImportError:  # pragma: no cover - environment fault
    jsonschema = None
    Draft202012Validator = None


class Hold(Exception):
    """Evidence is missing or cannot be confirmed; do not promote."""


class Invalid(Exception):
    """The candidate violates a machine predicate."""


class ToolError(Exception):
    """The tool or its inputs could not be used at all."""


def no_duplicate_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise Invalid("duplicate_json_key")
        result[key] = value
    return result


def reject_constant(_):
    raise Invalid("non_json_constant")


def read_json(path):
    try:
        return json.loads(
            Path(path).read_text(encoding="utf-8"),
            object_pairs_hook=no_duplicate_pairs,
            parse_constant=reject_constant,
        )
    except FileNotFoundError as exc:
        raise Hold("file_missing") from exc
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise Invalid("invalid_json") from exc


def digest_file(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def safe_file(root, locator):
    """Lexical + resolved path integrity check. Not an OS sandbox."""
    if not isinstance(locator, str) or not locator or "\\" in locator or "\x00" in locator:
        raise Invalid("invalid_locator")
    parts = locator.split("/")
    p = PurePosixPath(locator)
    if p.is_absolute() or PureWindowsPath(locator).drive or any(x in ("", ".", "..") for x in parts):
        raise Invalid("path_escape")
    try:
        root = Path(root).resolve(strict=True)
    except FileNotFoundError as exc:
        raise Hold("root_missing") from exc
    current = root
    for part in parts:
        current = current / part
        if current.is_symlink():
            raise Invalid("symlink_forbidden")
    try:
        resolved = current.resolve(strict=True)
    except FileNotFoundError as exc:
        raise Hold("artifact_missing") from exc
    if not resolved.is_relative_to(root) or not resolved.is_file():
        raise Invalid("not_admitted_file")
    return resolved


def verify_ref(root, ref):
    if not isinstance(ref, dict) or set(ref) != {"locator", "sha256"}:
        raise Invalid("ref_shape")
    if not isinstance(ref["sha256"], str) or not HEX.fullmatch(ref["sha256"]):
        raise Invalid("digest_shape")
    if digest_file(safe_file(root, ref["locator"])) != ref["sha256"]:
        raise Invalid("digest_mismatch")


def resolve_artifact(root, ref, expected_type=None):
    if not isinstance(ref, dict):
        raise Invalid("artifact_ref_shape")
    for key in ("subject_id", "artifact_type", "version", "locator", "sha256"):
        if key not in ref:
            raise Invalid("artifact_ref_missing_" + key)
    if expected_type and ref["artifact_type"] != expected_type:
        raise Invalid("artifact_type_mismatch")
    path = safe_file(root, ref["locator"])
    if digest_file(path) != ref["sha256"]:
        raise Invalid("digest_mismatch")
    return path


def load_schema(name):
    if Draft202012Validator is None:
        raise ToolError("jsonschema_unavailable")
    path = SCHEMA_DIR / name
    schema = read_json(path)
    try:
        Draft202012Validator.check_schema(schema)
    except Exception as exc:  # noqa: BLE001 - schema authoring fault
        raise ToolError("schema_invalid:" + type(exc).__name__) from exc
    return schema


def schema_check(document, schema_name):
    schema = load_schema(schema_name)
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(document), key=lambda e: list(e.absolute_path))
    if errors:
        first = errors[0]
        where = "/".join(str(p) for p in first.absolute_path) or "<root>"
        raise Invalid("schema:" + where + ":" + first.validator)


def parse_time(value):
    try:
        return datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError as exc:
        raise Invalid("bad_timestamp") from exc


def now_utc():
    return datetime.now(timezone.utc)


def add(findings, code, detail=None):
    row = {"code": code}
    if detail:
        row["detail"] = detail
    findings.append(row)


# ---------------------------------------------------------------------------
# baseline

def check_baseline(path, root):
    doc = read_json(path)
    schema_check(doc, "baseline.schema.json")
    findings = []

    source_ids = [s["source_id"] for s in doc["sources"]]
    req_ids = [r["requirement_id"] for r in doc["requirements"]]
    acc_ids = [a["acceptance_id"] for a in doc["acceptance"]]
    for name, ids in (("source", source_ids), ("requirement", req_ids), ("acceptance", acc_ids)):
        if len(set(ids)) != len(ids):
            raise Invalid(name + "_id_collision")
    evx_ids = [e["expectation_id"] for e in doc["expected_evidence"]]
    known = set(source_ids) | set(req_ids) | set(acc_ids) | set(evx_ids)

    source_by_id = {s["source_id"]: s for s in doc["sources"]}
    for locator_id in [s["source_id"] for s in doc["intent"]["source_locators"]]:
        if locator_id not in source_by_id:
            raise Invalid("intent_locator_unknown:" + locator_id)

    # Sources: verify bytes when resolvable; an unreadable normative source is a HOLD.
    for source in doc["sources"]:
        if source["status"] == "CONFLICT":
            raise Hold("source_conflict:" + source["source_id"])
        locator = source["locator"]
        candidate = Path(locator)
        try:
            if candidate.is_absolute():
                if not candidate.is_file():
                    raise Hold("source_missing:" + source["source_id"])
                if digest_file(candidate) != source["sha256"]:
                    raise Invalid("source_digest_mismatch:" + source["source_id"])
            else:
                safe = safe_file(root, locator)
                if digest_file(safe) != source["sha256"]:
                    raise Invalid("source_digest_mismatch:" + source["source_id"])
        except Hold:
            raise
        except Invalid:
            raise
        except OSError as exc:
            raise Hold("source_unreadable:" + source["source_id"]) from exc

    acc_by_id = {a["acceptance_id"]: a for a in doc["acceptance"]}
    req_by_id = {r["requirement_id"]: r for r in doc["requirements"]}

    na_items = {n["item_id"] for n in doc["applicability"]["not_applicable"]}
    for req in doc["requirements"]:
        if req["applicability"] == "NOT_APPLICABLE":
            if req["disposition"] != "NA_APPROVED" or req["requirement_id"] not in na_items:
                raise Invalid("unapproved_na:" + req["requirement_id"])

    for req in doc["requirements"]:
        for ref in req["source_refs"]:
            if ref not in source_by_id:
                raise Invalid("orphan_source_ref:" + ref)
        for acc in req["acceptance_ids"]:
            if acc not in acc_by_id:
                raise Invalid("orphan_acceptance_ref:" + acc)
            if req["requirement_id"] not in acc_by_id[acc]["requirement_ids"]:
                raise Invalid("asymmetric_link:" + req["requirement_id"] + "/" + acc)
        if req["applicability"] == "APPLICABLE":
            if not req["acceptance_ids"]:
                raise Invalid("requirement_without_acceptance:" + req["requirement_id"])
            for acc in req["acceptance_ids"]:
                if not acc_by_id[acc]["hard"]:
                    raise Invalid("hard_requirement_soft_acceptance:" + acc)
        if req["criticality"] in ("MUST", "MUST_NOT") and req["disposition"] in ("OPEN", "DEFERRED"):
            add(findings, "requirement_not_frozen", req["requirement_id"])

    for acc in doc["acceptance"]:
        for rid in acc["requirement_ids"]:
            if rid not in req_by_id:
                raise Invalid("orphan_requirement_ref:" + rid)
            if acc["acceptance_id"] not in req_by_id[rid]["acceptance_ids"]:
                raise Invalid("asymmetric_link:" + rid + "/" + acc["acceptance_id"])
        if acc["applicability"] == "NOT_APPLICABLE" and acc["acceptance_id"] not in na_items:
            raise Invalid("unapproved_na_acceptance:" + acc["acceptance_id"])

    verified = set()
    for link in doc["trace"]:
        for endpoint in (link["from_ref"], link["to_ref"]):
            if endpoint not in known:
                raise Invalid("trace_endpoint_unknown:" + endpoint)
        if link["relation"] == "derives" and (link["from_ref"] not in source_by_id or link["to_ref"] not in req_by_id):
            raise Invalid("bad_trace_direction:" + link["from_ref"] + "->" + link["to_ref"])
        if link["relation"] == "verifies":
            if link["from_ref"] not in req_by_id or link["to_ref"] not in acc_by_id:
                raise Invalid("bad_trace_direction:" + link["from_ref"] + "->" + link["to_ref"])
            verified.add(link["from_ref"])
        if link["relation"] == "binds" and (link["from_ref"] not in acc_by_id or link["to_ref"] not in set(evx_ids)):
            raise Invalid("bad_trace_direction:" + link["from_ref"] + "->" + link["to_ref"])

    for req in doc["requirements"]:
        if req["applicability"] == "APPLICABLE" and req["requirement_id"] not in verified:
            raise Invalid("requirement_without_trace:" + req["requirement_id"])

    rat = doc["ratification"]
    root_path = Path(root)
    record = Path(rat["record_locator"])
    if not record.is_absolute():
        record = root_path / record
    if not record.is_file():
        raise Hold("ratification_record_missing")
    if digest_file(record) != rat["record_sha256"]:
        raise Invalid("ratification_record_drift")
    if len(rat["approver"]) < 3:
        raise Invalid("ratification_approver_missing")

    for acc in doc["acceptance"]:
        if acc["applicability"] != "APPLICABLE":
            continue
        if not any(l["from_ref"] == acc["acceptance_id"] and l["relation"] == "binds" for l in doc["trace"]):
            raise Invalid("acceptance_without_evidence_expectation:" + acc["acceptance_id"])

    if doc["open_findings"]:
        for finding in doc["open_findings"]:
            if finding["blocking"] and finding["status"] == "OPEN":
                raise Hold("blocking_finding_open:" + finding["finding_id"])

    subject = {
        "subject_id": doc["subject_id"],
        "version": doc["version"],
        "baseline_sha256": digest_file(path),
        "requirements": len(req_ids),
        "acceptance": len(acc_ids),
        "sources": len(source_ids),
    }
    return subject, findings


# ---------------------------------------------------------------------------
# handoff

def latest_review(run, kind):
    matches = [r for r in run.get("reviews", []) if r["review_kind"] == kind]
    return matches[-1] if matches else None


def require_review(run, kind, baseline_sha, root, baseline_path, isolation_min=("LOGICAL_REVIEW", "CONTEXT_ISOLATED", "INDEPENDENT")):
    review = latest_review(run, kind)
    if review is None:
        raise Hold("missing_" + kind.lower() + "_review")
    if review["verdict"] != "PASS":
        raise Invalid(kind.lower() + "_review_not_pass:" + review["verdict"])
    if review["baseline_ref"]["sha256"] != baseline_sha:
        raise Invalid(kind.lower() + "_review_stale_baseline")
    if review["subject_ref"]["sha256"] != baseline_sha:
        raise Invalid(kind.lower() + "_review_foreign_subject")
    if review["isolation"] not in isolation_min:
        raise Invalid(kind.lower() + "_review_not_isolated")
    if "placeholder" in review["reviewer_identity"].lower():
        raise Invalid(kind.lower() + "_review_placeholder_identity")
    for finding in review["findings"]:
        if finding["blocking"] and finding["status"] == "OPEN":
            raise Hold(kind.lower() + "_blocking_finding")
    # A review is only real if its receipt exists and it was written after the
    # baseline bytes it claims to review.
    if not review.get("receipt_refs"):
        raise Hold(kind.lower() + "_review_without_receipt")
    for receipt in review["receipt_refs"]:
        try:
            safe_file(root, receipt)
        except (Hold, Invalid) as exc:
            raise Hold(kind.lower() + "_receipt_unreadable:" + receipt.split("/")[-1]) from exc
    reviewed_at = parse_time(review["reviewed_at"])
    if reviewed_at > now_utc():
        raise Invalid(kind.lower() + "_review_future")
    if reviewed_at < datetime.fromtimestamp(Path(baseline_path).stat().st_mtime, timezone.utc):
        raise Invalid(kind.lower() + "_review_predates_baseline")
    return review


def git_head(root):
    try:
        out = subprocess.run(
            ["git", "-C", str(root), "rev-parse", "HEAD"],
            capture_output=True, text=True, timeout=20, check=False,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        raise Hold("git_unavailable") from exc
    if out.returncode != 0:
        raise Hold("git_head_unreadable")
    return out.stdout.strip()


def check_handoff(run_path, stage, root):
    run = read_json(run_path)
    schema_check(run, "run.schema.json")
    findings = []

    base_ref = run["baseline_ref"]
    base_path = resolve_artifact(root, base_ref, "baseline")
    base_doc = read_json(base_path)
    schema_check(base_doc, "baseline.schema.json")
    base_sha = digest_file(base_path)
    if base_ref["sha256"] != base_sha:
        raise Invalid("baseline_digest_mismatch")
    if base_doc["subject_id"] != run["subject_id"] or base_ref["subject_id"] != run["subject_id"]:
        raise Invalid("subject_mismatch")
    if base_doc["version"] != base_ref["version"]:
        raise Invalid("baseline_version_mismatch")

    require_review(run, "PI", base_sha, root, base_path)

    # plan/ORSP must reference the same baseline and may not re-declare it.
    if run["orsp"]["baseline_ref"]["sha256"] != base_sha:
        raise Invalid("orsp_foreign_baseline")

    req_by_id = {r["requirement_id"]: r for r in base_doc["requirements"]}
    acc_by_id = {a["acceptance_id"]: a for a in base_doc["acceptance"]}

    if stage == "pi-to-oaea":
        if run["state"] not in ("PI_READY", "PREDEV_READY", "EXECUTION_ADMITTED", "IMPLEMENTED", "VERIFIED", "QUALIFIED"):
            raise Invalid("state_before_pi_ready")
        for rid in run["orsp"]["requirement_ids"]:
            if rid not in req_by_id:
                raise Invalid("orsp_unknown_requirement:" + rid)
        return subject_of(run, base_sha, stage), findings

    if stage != "oaea-to-executor":
        raise ToolError("unknown_stage")

    if run["state"] not in ("PREDEV_READY", "EXECUTION_ADMITTED", "IMPLEMENTED", "VERIFIED", "QUALIFIED"):
        raise Invalid("state_before_predev_ready")
    require_review(run, "CONTRACT", base_sha, root, base_path)

    # ORSP must keep every applicable requirement and the exact acceptance set.
    orsp_reqs = set(run["orsp"]["requirement_ids"])
    applicable = {r["requirement_id"] for r in base_doc["requirements"] if r["applicability"] == "APPLICABLE"}
    missing = applicable - orsp_reqs
    if missing:
        raise Invalid("orsp_missing_requirements:" + ",".join(sorted(missing)))
    unknown = orsp_reqs - set(req_by_id)
    if unknown:
        raise Invalid("orsp_unknown_requirement:" + ",".join(sorted(unknown)))
    expected_acc = set()
    for rid in orsp_reqs:
        expected_acc.update(req_by_id[rid]["acceptance_ids"])
    if set(run["orsp"]["acceptance_ids"]) != expected_acc:
        raise Invalid("orsp_acceptance_set_mismatch")

    outside = set(run["plan"]["affected_ids"]) - set(req_by_id) - set(acc_by_id)
    if outside:
        add(findings, "affected_ids_outside_baseline", ",".join(sorted(outside)))

    # Plan-side expectation coverage: every applicable acceptance has a POS test.
    covered = set()
    for test in run["ovqp_plan"]["requirement_derived_tests"]:
        covered.update(test["requirement_ids"])
    for acc in base_doc["acceptance"]:
        if acc["applicability"] != "APPLICABLE":
            continue
        if not set(acc["requirement_ids"]) & covered:
            raise Invalid("acceptance_without_plan_test:" + acc["acceptance_id"])

    policy_path = resolve_artifact(root, run["recp"]["policy_ref"], "policy")
    policy = read_json(policy_path)
    schema_check(policy, "owner-policy.schema.json")
    if parse_time(policy["expires_at"]) <= now_utc():
        raise Invalid("policy_expired")
    if not set(run["plan"]["scope"]) <= set(policy["allowed_scopes"]) | {"scoped-e2e:p01"}:
        raise Invalid("plan_scope_outside_policy")
    if "SCOPED_E2E" not in policy["allowed_effects"] and run["mode"] == "native-e2e":
        raise Invalid("policy_missing_scoped_e2e")

    # Context currentness: a repo context must match the real HEAD right now.
    ctx = run["context"]
    if ctx["kind"] == "repo":
        head = ctx["head"]
        if not head or set(head) == {"0"} or head.lower() in ("unknown", "head"):
            raise Invalid("fabricated_head")
        actual = git_head(ctx["root_ref"])
        if actual != head:
            raise Hold("stale_head:" + actual[:12])
        if ctx["dirty"] is not False:
            raise Hold("dirty_context")
    elif ctx["kind"] == "artifact":
        if not Path(ctx["root_ref"]).exists():
            raise Hold("artifact_root_missing")

    if run["context"]["observed_at"] > now_utc().isoformat():
        raise Invalid("future_observation")

    return subject_of(run, base_sha, stage), findings


def subject_of(run, base_sha, stage):
    return {
        "run_id": run["run_id"],
        "subject_id": run["subject_id"],
        "stage": stage,
        "baseline_sha256": base_sha,
    }


# ---------------------------------------------------------------------------
# admission

def check_admission(run_path, policy_path, root):
    run = read_json(run_path)
    schema_check(run, "run.schema.json")
    policy = read_json(policy_path)
    schema_check(policy, "owner-policy.schema.json")
    findings = []

    policy_sha = digest_file(policy_path)
    if run["recp"]["policy_ref"]["sha256"] != policy_sha:
        raise Invalid("policy_ref_mismatch")
    if parse_time(policy["expires_at"]) <= now_utc():
        raise Invalid("policy_expired")
    if parse_time(policy["approved_at"]) > now_utc():
        raise Invalid("policy_not_yet_valid")

    admission = run["admission"]
    if admission is None:
        raise Hold("no_receiver_record")
    if admission["decision"] == "DENY":
        raise Invalid("receiver_denied")
    if admission["decision"] == "HOLD":
        raise Hold("receiver_hold")
    if admission["policy_ref"] != policy["policy_id"]:
        raise Invalid("admission_policy_mismatch")
    if parse_time(admission["expires_at"]) <= now_utc():
        raise Invalid("admission_expired")
    if parse_time(admission["granted_at"]) > now_utc():
        raise Invalid("admission_future_grant")
    if not admission["enforcement"]:
        raise Hold("missing_enforcement_readback")
    if not set(run["plan"]["scope"]) <= set(admission["scope"]):
        raise Invalid("admission_scope_too_narrow")
    if not admission["independent"]:
        add(findings, "admission_not_independent", admission["receiver_kind"])
    subject = {
        "run_id": run["run_id"],
        "policy_id": policy["policy_id"],
        "policy_sha256": policy_sha,
        "receiver_kind": admission["receiver_kind"],
    }
    return subject, findings


# ---------------------------------------------------------------------------
# result

def required_machine_tests(root):
    path = Path(root) / "tests" / "required-machine-tests.json"
    if not path.is_file():
        return None
    return read_json(path)


def check_result(run_path, root):
    run = read_json(run_path)
    schema_check(run, "run.schema.json")
    findings = []

    candidate = run["candidate_ref"]
    if candidate is None:
        raise Hold("no_candidate")
    cand_path = resolve_artifact(root, candidate, "candidate")
    cand_sha = digest_file(cand_path)
    manifest = read_json(cand_path)
    for entry in manifest.get("files", []):
        target = Path(root) / entry["path"]
        if not target.is_file() or digest_file(target) != entry["sha256"]:
            raise Invalid("candidate_manifest_drift:" + entry["path"])

    admission = run["admission"]
    if admission is None or admission["decision"] != "ADMIT":
        raise Hold("not_admitted")
    if parse_time(admission["expires_at"]) <= now_utc():
        raise Hold("admission_expired_at_result")

    if not run["evidence"]:
        raise Hold("no_evidence")

    seen_tests = set()
    for ev in run["evidence"]:
        raw = resolve_artifact(root, ev["raw_ref"], "evidence")
        if ev["result"] == "FAIL":
            raise Invalid("evidence_fail:" + ev["evidence_id"])
        if ev["result"] in ("UNKNOWN", "NOT_EXECUTED"):
            raise Hold("evidence_" + ev["result"].lower() + ":" + ev["evidence_id"])
        if ev["candidate_sha256"] != cand_sha:
            raise Invalid("evidence_candidate_mismatch:" + ev["evidence_id"])
        if raw.stat().st_size == 0:
            raise Hold("empty_raw")
        seen_tests.add(ev["test_id"])

    required = required_machine_tests(root)
    if required is not None:
        for test_id in required.get("required_test_ids", []):
            if test_id not in seen_tests:
                raise Hold("required_test_missing:" + test_id)
        if required.get("candidate_sha256") not in (None, cand_sha):
            raise Invalid("required_set_foreign_candidate")

    qualification = run["qualification"]
    if qualification is None:
        raise Hold("no_qualification")
    if qualification["isolation"] == "SELF_CHECK":
        raise Invalid("qualification_self_check")
    hard_views = ["outcome_value", "requirements", "implementation_quality", "governance", "evidence_integrity"]
    for view in hard_views:
        if qualification["views"][view] != "PASS":
            raise Hold("view_not_pass:" + view)

    if qualification["verdict"] == "QUALIFIED" and not admission["independent"]:
        raise Invalid("claim_ceiling_exceeded")
    if qualification["verdict"] not in ("QUALIFIED", "VERIFIED"):
        raise Hold("qualification_not_positive")
    if run["claim"] == "QUALIFIED_SCOPED" and not admission["independent"]:
        raise Invalid("claim_exceeds_admission")
    if run["claim"] not in ("VERIFIED_SCOPED", "QUALIFIED_SCOPED"):
        raise Hold("claim_not_verified")

    subject = {
        "run_id": run["run_id"],
        "candidate_sha256": cand_sha,
        "tests": sorted(seen_tests),
        "verdict": qualification["verdict"],
    }
    return subject, findings


# ---------------------------------------------------------------------------
# package

SECRET_PATTERNS = [
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
]
REF_RE = re.compile(r"(?:references|assets)/[A-Za-z0-9._/-]+\.[A-Za-z0-9]+")


def frontmatter(text):
    if not text.startswith("---"):
        raise Invalid("missing_frontmatter")
    end = text.find("\n---", 3)
    if end == -1:
        raise Invalid("unterminated_frontmatter")
    block = text[3:end].strip("\n")
    fields = {}
    key = None
    for line in block.splitlines():
        if not line.strip():
            continue
        if line[:1].isspace() and key:
            fields[key] = (fields[key] + " " + line.strip()).strip()
            continue
        if ":" not in line:
            raise Invalid("bad_frontmatter_line")
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip()
    return fields


def package_files(package):
    files = []
    for entry in sorted(package.rglob("*")):
        if entry.is_symlink():
            raise Invalid("symlink_in_package")
        if entry.is_file():
            files.append(entry)
    if not files:
        raise Invalid("empty_package")
    return files


def check_package(package_dir, shared_dir):
    package = Path(package_dir).resolve(strict=True)
    if not package.is_dir():
        raise Invalid("package_not_directory")
    slug = package.name
    findings = []
    files = package_files(package)
    rel = {f.relative_to(package).as_posix(): f for f in files}

    plugin_json = ".codex-plugin/plugin.json"
    skill_md = "skills/" + slug + "/SKILL.md"
    for required in (plugin_json, skill_md):
        if required not in rel:
            raise Invalid("missing_asset:" + required)

    manifest = read_json(rel[plugin_json])
    if manifest.get("name") != slug:
        raise Invalid("manifest_name_mismatch")
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", str(manifest.get("version", ""))):
        raise Invalid("manifest_version_invalid")
    if not str(manifest.get("description", "")).strip():
        raise Invalid("manifest_description_missing")
    if manifest.get("skills") != "./skills/":
        raise Invalid("manifest_skills_path")

    text = rel[skill_md].read_text(encoding="utf-8")
    fields = frontmatter(text)
    if fields.get("name") != slug:
        raise Invalid("skill_name_mismatch")
    if len(fields.get("description", "")) < 40:
        raise Invalid("skill_description_too_short")

    for match in REF_RE.findall(text):
        if match not in rel:
            raise Invalid("unresolved_reference:" + match)

    for path in rel:
        if path in (plugin_json, skill_md):
            continue
        if path.startswith("references/") and path.endswith(".md"):
            continue
        if path in ("THIRD_PARTY_NOTICES.md", "LICENSE"):
            continue
        if path == ".shared-manifest.json":
            continue
        raise Invalid("unexpected_asset:" + path)

    manifest_data = read_json(rel[".shared-manifest.json"]) if ".shared-manifest.json" in rel else None
    if manifest_data is None:
        raise Invalid("shared_manifest_missing")
    for name, expected in manifest_data["shared"].items():
        base = Path(name).name
        target = rel.get("references/" + base)
        if target is None:
            raise Invalid("shared_projection_missing:" + base)
        if digest_file(target) != expected:
            raise Invalid("shared_projection_drift:" + base)
        source = Path(shared_dir) / name
        if not source.is_file() or digest_file(source) != expected:
            raise Invalid("shared_source_drift:" + base)

    for path, file in rel.items():
        if file.suffix.lower() in (".py", ".sh", ".js", ".bat", ".ps1"):
            raise Invalid("unexpected_script:" + path)
        try:
            message = file.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for pattern in SECRET_PATTERNS:
            if pattern.search(message):
                raise Invalid("secret_material:" + path)

    subject = {"package": slug, "files": len(rel), "version": manifest["version"]}
    return subject, findings


# ---------------------------------------------------------------------------
# bootstrap integrity (kept for backwards compatibility)

def check_manifest(root, manifest, expected):
    if not isinstance(manifest, dict) or set(manifest) != {"files"}:
        raise Invalid("manifest_shape")
    rows = manifest["files"]
    if not isinstance(rows, list) or not rows:
        raise Invalid("empty_manifest")
    if not isinstance(expected, list) or not expected or not all(isinstance(x, str) and x for x in expected):
        raise Hold("expected_set_missing")
    if len(set(expected)) != len(expected):
        raise Invalid("duplicate_expected")
    found = set()
    for row in rows:
        verify_ref(root, row)
        loc = row["locator"]
        if loc in found:
            raise Invalid("duplicate_locator")
        found.add(loc)
    if found != set(expected):
        raise Invalid("manifest_exact_set_mismatch")
    return len(found)


# ---------------------------------------------------------------------------
# CLI

def build_parser():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="check", required=True)

    base = sub.add_parser("baseline", help="validate a requirements/design baseline")
    base.add_argument("--file", required=True)
    base.add_argument("--root", default=".")

    hand = sub.add_parser("handoff", help="validate a handoff stage")
    hand.add_argument("--run", required=True)
    hand.add_argument("--stage", required=True, choices=["pi-to-oaea", "oaea-to-executor"])
    hand.add_argument("--root", default=".")

    adm = sub.add_parser("admission", help="validate receiver admission")
    adm.add_argument("--run", required=True)
    adm.add_argument("--policy", required=True)
    adm.add_argument("--root", default=".")

    res = sub.add_parser("result", help="validate result evidence")
    res.add_argument("--run", required=True)
    res.add_argument("--root", default=".")

    pkg = sub.add_parser("package", help="validate a generated plugin package")
    pkg.add_argument("--dir", required=True)
    pkg.add_argument("--shared", default="shared")

    pre = sub.add_parser("preflight", help="bootstrap exact-set integrity")
    pre.add_argument("--root", required=True)
    pre.add_argument("--manifest", required=True)
    pre.add_argument("--expected", required=True)

    ref = sub.add_parser("verify-ref", help="bootstrap single-ref integrity")
    ref.add_argument("--root", required=True)
    ref.add_argument("--ref", required=True)
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    result = {
        "check": args.check,
        "subject_ref": None,
        "verdict": "HOLD",
        "first_failed_invariant": None,
        "findings": [],
        "evidence_refs": [],
        "claim_ceiling": "MACHINE_INTEGRITY_ONLY",
    }
    try:
        if args.check == "baseline":
            result["subject_ref"], extra = check_baseline(args.file, args.root)
            result["findings"].extend(extra)
            result["claim_ceiling"] = "SHAPE_AND_REFERENCE_INTEGRITY_ONLY"
        elif args.check == "handoff":
            result["subject_ref"], extra = check_handoff(args.run, args.stage, args.root)
            result["findings"].extend(extra)
            result["claim_ceiling"] = "HANDOFF_PREDICATES_NOT_ADMISSION"
        elif args.check == "admission":
            result["subject_ref"], extra = check_admission(args.run, args.policy, args.root)
            result["findings"].extend(extra)
            result["claim_ceiling"] = "ADMISSION_RECORD_SHAPE_NOT_EXTERNAL_AUTHORITY"
        elif args.check == "result":
            result["subject_ref"], extra = check_result(args.run, args.root)
            result["findings"].extend(extra)
            result["claim_ceiling"] = "SCOPE_BOUND_QUALIFICATION_INPUT_ONLY"
        elif args.check == "package":
            result["subject_ref"], extra = check_package(args.dir, args.shared)
            result["findings"].extend(extra)
            result["claim_ceiling"] = "STATIC_INTEGRITY_NOT_INSTALL"
        elif args.check == "preflight":
            result["files_verified"] = check_manifest(
                args.root, read_json(Path(args.manifest)), read_json(Path(args.expected))
            )
            result["subject_ref"] = {
                "manifest_sha256": digest_file(Path(args.manifest)),
                "expected_sha256": digest_file(Path(args.expected)),
            }
            result["claim_ceiling"] = "INTEGRITY_CHECK_ONLY"
        else:
            row = read_json(Path(args.ref))
            verify_ref(args.root, row)
            result["subject_ref"] = row
            result["claim_ceiling"] = "INTEGRITY_CHECK_ONLY"
        result["verdict"] = "PASS"
        code = 0
    except Invalid as exc:
        result.update(verdict="FAIL", first_failed_invariant=str(exc))
        code = 1
    except Hold as exc:
        result.update(verdict="HOLD", first_failed_invariant=str(exc))
        code = 2
    except ToolError as exc:
        result.update(verdict="ERROR", first_failed_invariant=str(exc))
        code = 3
    except (OSError, ValueError, TypeError):
        result.update(verdict="ERROR", first_failed_invariant="io_or_parser_error")
        code = 3
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    return code


if __name__ == "__main__":
    sys.exit(main())
