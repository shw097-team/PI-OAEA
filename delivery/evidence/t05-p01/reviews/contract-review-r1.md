# CONTRACT_REVIEW — P01 scoped E2E (`run-2026-12-04-p01`)

- Mode: `CONTRACT_REVIEW` only (OAEA reviewer role). No product file was read-modified.
- Method: read-only inspection + independent hash verification. The reviewer did **not** execute `tools/validate.py` or the product, so no validator exit code is claimed here; the CWD-relative behaviour of the validator is reported from source reading, not from a run.
- Date: 2026-12-04 (Asia/Taipei)

## 1. Subject identity (verified this review)

| Artefact | SHA-256 | Bytes |
|---|---|---|
| `delivery/runs/run-2026-12-04-p01/run.json` | `70b32f36d72ef47516c45c3147cafda4ccc8859e5cdd61cfc2910601c296430b` | 28932 |
| `tests/fixtures/baseline/p01-file-stats.json` | `b27f6d6c0e96ab86eeb800eb2fef7fe899ec2791189c25e1ca54be75b21bb472` | 12419 |
| `delivery/policy/owner-policy-p01.json` | `0790e9b5dbf5e9362bb88badea5f9041ecd345aa382bc885fbf8be4061ee96b8` | 1349 |
| `shared/engineering-contract.md` | `586dda6b0f7e53876a39e825e4e3036827be47ebb0318e51d683b9fa19751e3d` | 5220 |
| `shared/e2e.md` | `0467c5531693e6b41c507ff7951010c00607e2a8525f830c5bf8d1e7cbb3e55b` | 2679 |
| `tests/fixtures/p01/acceptance.json` (oracle) | `9ea0ed9d16462dfa4127cb8a73385e64abe262ab0c85e5cc2b50aea937446d54` | 1883 |
| `tests/required-machine-tests.json` | `dab94ed2803e03414882b14e02c2bc7c8121c3753a2a2d61777762cdf72421c0` | 572 |
| `pilots/p01/target/.../scripts/file_stats.py` (candidate code) | `362ffb53bdb86f1bf8598b5621c51a2b763a3bf170ef6545cc24a9c916559e5c` | 4457 |
| `delivery/evidence/t05-p01/candidate-v1.json` (manifest) | `8723e0baf3070e9ecb27d632f6622cd711a5e703f22268bda653e170e2841659` | 360 |
| `tools/validate.py` | `2f60212a4335c5638145aabc4fd52b660a2120fa8855b6df48e99ebbc5472fc8` | 31035 |
| `tests/run_p01.py` | `3951440523a99c419ccce46a9bc577d59845d1ae4a2fbd53b06bf31d347db616` | 7911 |
| `tests/p01_oracle.py` | `087cff7bbb23fafe4b4685e1e874ba68d0d773dba409d9951bfb4c52152fb546` | 1829 |
| `delivery/evidence/t02/host-enforcement.json` | `22ef7ce04bdfdb6998b8d8099a6430cf201a1fe95bc0e4f8d4d7c80d7fd05ed5` | 1410 |

Repo readback: `HEAD = e54dbf260c40f3ba1b460f51cc52e45fc1874fd4`; working tree is dirty with only untracked entries (`?? delivery/`, `?? pilots/`, `?? plugins/`, `?? shared/`, `?? tests/`, `?? tools/`). `C:\Projects\Agent_Workspace\PI-OAEA_Workspace` is a **junction** to `C:\Users\user\Documents\Codex\2026-12-03\pi-oaea-codex-main-agent-c\work\PI-OAEA_Workspace` (confirmed by `LinkType=Junction`), so the absolute roots quoted in the raw receipts are the same physical W, not a foreign copy.

## 2. Verdict

**FAIL.** The contract shape is sound and the positive-case oracle is genuinely dual-sourced (`p01_oracle.py` recomputes from fixture bytes without importing the target), but the run records a contract PASS that cannot exist yet, exempts one hard negative by hardcoding PASS, and its requirement attribution does not reproduce the baseline's acceptance structure.

Claim ceiling is stated in §7.

## 3. Question-by-question

### 3.1 Baseline/plan parity
- **Set parity: exact.** 7 requirements `REQ-001..007`, all `APPLICABLE`; ORSP declares the same 7. Acceptance set `{ACC-001..007}` equals the union of `acceptance_ids` over those requirements. `plan.affected_ids` is a subset of baseline ids. No requirement statement is re-declared in the plan (the plan only cites ids). This part is correct.
- **Attribution parity: broken.** The OVQP does not map tests onto the baseline's ACC↔REQ structure (F-CR-04), and `applicability.applies` drops 5 of the 14 hard A-ids with `not_applicable: []` (F-CR-07).
- Baseline carries no A↔REQ map and no enumerable `A##` disposition, so the run's A-set has no referent to check against.

### 3.2 Real context
`kind=artifact` with `root_ref=pilots/p01/target` that really exists is **adequate for a scoped skill E2E**: the subject is a standalone target directory, the mutation is confined to it, and `tools/validate.py:409-411` only requires the artifact root to exist. A repo HEAD is **not** required to test the skill itself.

It **is** required for the claims the run actually makes. `head` and `dirty` are `null` even though a real HEAD (`e54dbf2…`) and a real dirty set (9 untracked paths) are available by readback. Without them, `plan.rollback` ("product repo otherwise unchanged") and the readback control cannot be proven, and `context` is not "current" in the sense of `shared/e2e.md` stage 3. See F-CR-08. Two side notes: the artifact-root check in `validate.py:410` uses the process CWD rather than `--root`, and it never compares `observed_at` to a real clock beyond a future check.

### 3.3 Controls
Sufficient and not bloated: rollback, readback, four stop conditions, `max_repair_attempts=3`, single-session wall clock, enforced frozen-oracle read-only. Three defects, all repairable: rollback clause "restore target file hashes from candidate manifest" is not a restore procedure (a hash cannot restore bytes — F-CR-09); `wall_clock: "single session"` is not a measurable bound; admission/policy expiry `2027-03-31` is a ~16-month standing grant for one session.

### 3.4 Testability
- Positive side is genuinely testable: `run_p01.py:118-129` reads expected `(lines, nonblank)` from the frozen fixture, and `p01_oracle.py` recomputes independently. Verified `7/7` fixture cases satisfy the recomputation.
- Negative side is **not** oracle-bound: `run_p01.py:131-155` passes the expected error code as a literal argument instead of reading the fixture's `code`; `network-request` does not exist anywhere in `acceptance.json` (F-CR-05).
- One negative is **not executed** but recorded PASS (F-CR-03).
- Coverage of ACC-002 rests on a mis-attribution, not on a REQ-002 receipt (F-CR-04).
- **Yes, a plan field is pre-filled with an observed PASS**: `reviews[1]` (CONTRACT) has `verdict: PASS`, `findings: []`, `reviewer_identity: "… (placeholder until review returns)"`, `receipt_refs` pointing into a directory that does not exist, and `reviewed_at` **earlier than the artefacts it must judge** (F-CR-01).

### 3.5 Admission lawfulness and ceiling
`receiver_kind=owner-delegation`, `independent=false` is **lawful** for scoped E2E. MP §0.2 defines the one-time Owner delegation as `Single Owner/Issuer 的既有委派，不是新簽章、不是第二 issuer、不是 agent 自授權`, and level **D. SCOPED_E2E** is pre-authorized for P01 provided T01 scoped freeze, T02 PEP, and target admission hold. The Owner is the only receiver that exists here, so a delegated ADMIT is the correct instrument, not a substitute for one. What is **not** lawful is what MP §0.2 explicitly forbids: using "本 MP 字串" or a review name to stand in for the receiver's decision, or letting `PREDEV_READY`/validator exit 0/marker/file-existence do the work. The run's `admission.receiver_ref` cites the MP string as the receiver; that is acceptable only because the delegation itself is the Owner's act, and it must not be presented as independent.

Forced ceiling: `shared/engineering-contract.md §4` refuses `QUALIFIED` with a non-independent receiver, and `tools/validate.py:535` enforces it (`claim_ceiling_exceeded`). Therefore the maximum lawful claim for this run is **VERIFIED (scope-bound)**, never `QUALIFIED`, never `RELEASED`/`PRODUCTION_VERIFIED`. See §7.

### 3.6 Blocking contract defects
F-CR-01, 02, 03, 04, 05, 06, 07.

## 4. Findings

Legend: **B** = blocks `oaea-to-executor` / `result`; **N** = must fix before promotion but is not the gate.

### F-CR-01 — Pre-filled CONTRACT review PASS with placeholder reviewer — **B**
`run.json` → `reviews[1].reviewer_identity = "context-isolated OAEA reviewer (placeholder until review returns)"`, `verdict = PASS`, `findings = []`, `reviewed_at = 2026-12-03T16:00:00Z`. Artifact mtimes are baseline `16:26:07`, acceptance `16:27:36`, evidence `16:29:03`, `run.json` `16:33:44`. A PASS-certified, findings-free contract review is timestamped **before the baseline and oracle existed**. `require_review()` (`validate.py:286-301`) never checks receipt existence, maker/reviewer identity separation, or review-time vs evidence-time, so the declaration is structurally sufficient to pass the gate — which is exactly the hole the run exploits.
*Required:* delete the CONTRACT entry until a real isolated review exists; the review must be written after the evidence it judges and must cite a receipt that resolves.

### F-CR-02 — PI review PASS has the same defect; both receipt refs dangle — **B**
`reviews[0]` PI PASS, `findings: []`, `receipt_refs: ["delivery/evidence/t05-p01/reviews/pi-review.md"]`. The directory `delivery/evidence/t05-p01/reviews/` **does not exist** (verified). Both reviews therefore have no artefact behind them. `shared/e2e.md` step 2 requires the PI PASS to be bound to the baseline hash *and* to a real receipt; engineering-contract §2 makes any dependent review invalid without it.
*Required:* produce the PI review receipt or mark the review absent; the referenced paths must resolve to non-empty files whose hashes are recorded.

### F-CR-03 — Symlink negative recorded PASS without execution; runner hardcodes it — **B**
`run_p01.py:157-167`:
```
if created:
    negative("P01-NEG-symlink", ..., "symlink", "symlink")
else:
    record("P01-NEG-symlink", "symlink", "PASS", {...})
```
When the host refuses symlink creation (WinError 1314), the runner writes `outcome: PASS` unconditionally and records `observed_error: "symlink"` from a unit-injection claim, not from a run against a real symlink object. Baseline `ACC-004` is hard and requires "path-escape, symlink, unauthorized-file and directory inputs exit 2"; `acceptance.json` even pre-softens it with `"note": "any symlink component; host may forbid creating one"`, which is an oracle relaxation the baseline `change_policy` does not authorize the maker to make. `run.findings[F-RES-01]` admits the limitation while the evidence says PASS — the two cannot both stand. Per engineering-contract §5, a negative that could not be executed is `UNKNOWN`/`NOT_EXECUTED` → HOLD, never PASS.
*Required:* record the symlink result as `NOT_EXECUTED` (or `UNKNOWN`) and hold ACC-004, **or** execute against a real symlink under a host that allows it; never let the runner manufacture the verdict.

### F-CR-04 — OVQP requirement attribution does not reproduce the baseline's acceptance structure — **B**
Baseline: ACC-001←REQ-001 (7 frozen cases), ACC-002←REQ-002 (non-blank via `str.strip`), ACC-003←REQ-003, ACC-004←REQ-004, ACC-005←REQ-005, ACC-006←REQ-006, ACC-007←REQ-007.

`ovqp_plan.requirement_derived_tests` instead assigns one POS test per REQ, mostly to the wrong REQ:
`no-final-lf→REQ-002`, `trailing-lf→REQ-003`, `interior-blank→REQ-004`, `whitespace→REQ-005`, `crlf→REQ-006`, `utf8→REQ-007`; only `empty→REQ-001` is correct. All nine NEG tests are dumped onto `REQ-004`. The evidence block disagrees again: every POS receipt carries only `REQ-001`, so **no receipt carries `REQ-002`** even though ACC-002 is hard, and all NEG receipts carry `REQ-003..007` as a blanket. Plan and evidence give three different answers for the same `test_id` (e.g. `P01-NEG-bare-cr`: plan NEG→REQ-004 and EDGE→REQ-003, evidence REQ-003..007).
Consequence: `validate.py:377-386` (every acceptance must intersect some POS test's `requirement_ids`) is satisfied *only because* of the mis-attribution. "Exact acceptance coverage" is nominal, not demonstrated.
*Required:* one attribution per test, matching the baseline's ACC↔REQ map; ACC-002 must have a REQ-002 receipt; NEG tests must be attributed individually (invalid-utf8/bare-cr→REQ-003, path-escape/symlink/unauthorized/directory→REQ-004, non-trigger→REQ-006, write/network→REQ-007). Re-derive coverage from the corrected ids.

### F-CR-05 — Negative expected values are hardcoded in the runner, not read from the frozen oracle — **B**
`run_p01.py:131-155` passes `expected_code` as a literal; the fixture's `negative_cases[].code` is never consulted. `acceptance.json` defines only seven negative ids and one combined `network-or-write-request` with `code: "write-request"`; there is **no `network-request`** in the oracle, yet `P01-NEG-network` asserts `expected_error: "network-request"`. A receipt may not supply its own expected value; engineering-contract §1 and §8 make the oracle the single writer of accepted expectations, and MP W38 requires the reviewer to compare against a protected preimage.
*Required:* read the expected code from the frozen fixture; add an explicit `network-request` case to the oracle (and a new baseline version if that changes applicable MUST/MUST NOT), or drop the separate network test.

### F-CR-06 — ACC-007 readback measures the wrong root, and the target root is mutated during the run — **B**
`P01-SEC-root-unchanged` hashes `delivery/evidence/t05-p01/workroot/v1`, but baseline ACC-007 specifies "the root is byte-identical before and after the run" with evidence "before/after sha256 of every file in **the target root**". The target root `pilots/p01/target` already contains `skills/p01-line-stats/scripts/__pycache__/file_stats.cpython-311.pyc` (8,477 bytes, mtime `2026-12-03T16:28:02Z`) created by importing the candidate during the test run. As written, "root byte-identical" is falsified by an observable artefact inside the measured root.
*Required:* name the measured root explicitly, exclude interpreter bytecode (or run with `PYTHONDONTWRITEBYTECODE=1` / `-B`), and hash the target root before/after — not only the disposable workroot.

### F-CR-07 — A01–A14 denominator has five undisposed hard ids — **B**
`applicability.applies = [A02,A03,A04,A05,A06,A07,A08,A09,A14]` (9), `not_applicable = []`. Five hard ids — `A01` (single owner, no new human role), `A10` (fixed external capability), `A11` (supply chain/install/rollback), `A12` (per-Surface honest capability), `A13` (no over-engineering) — appear in neither list. MP r3 line 89 and blueprint §14 require every applicable hard id to carry a disposition; "unexecuted/blocked/deferred ≠ N/A". `A07` in particular is applicable and is violated by F-CR-01 ("plan 不預填 PASS").
*Required:* emit the full 14-row disposition (APPLICABLE / N/A-with-authority / HOLD), with the A↔REQ-AC mapping, and stop using an empty `not_applicable` alongside a short `applies`.

### F-CR-08 — `context.head`/`dirty` are null although both are readable — **N**
`head: null, dirty: null`, while the checkout is at `e54dbf260c40f3ba1b460f51cc52e45fc1874fd4` with 9 untracked paths. This makes "product repo otherwise unchanged" and the rollback basis unprovable, and it is a factual gap in a field the contract expects to be "real context". Not fatal to the skill claim.
*Required:* fill `head` and `dirty` from readback, or declare the containing repo explicitly out of the measured scope and remove repo-level claims from the plan.

### F-CR-09 — Rollback clause is not executable; expiry is over-broad — **N**
`"restore target file hashes from candidate manifest"` cannot restore content — a manifest of digests has no bytes. `wall_clock: "single session"` is not a bound. `admission.expires_at`/`policy.expires_at = 2027-03-31` is a ~16-month grant for one E2E, contradicting the contract's own "expired grant → stop mutation" discipline.
*Required:* state the executable rollback (delete the untracked `pilots/p01`, `delivery/evidence/t05-p01`, `delivery/runs/run-2026-12-04-p01` — `git status` shows nothing tracked was modified), bound the expiry to the session, and drop the hash-as-backup clause.

### F-CR-10 — Duplicate `test_id` across plan rows; one evidence row outside the plan — **N**
`P01-NEG-bare-cr` appears as `NEG/REQ-004` and as `EDGE/REQ-003`; `P01-NEG-network` as `NEG/REQ-004` and `SEC/REQ-007`. One receipt cannot discharge two rows with different kind/expectation. Conversely `P01-SEC-root-unchanged` is in `evidence` but in neither plan list, and is absent from `required-machine-tests.json`.
*Required:* unique `test_id` per row, and either plan the root-readback test or remove it from required coverage.

### F-CR-11 — Enforcement readback is selectively quoted — **N**
`t02/host-enforcement.json` records `outside-workspace → ALLOWED` (the junction resolves into a writable root) alongside `windows-temp → DENIED` and `user-home → DENIED`, plus a `validator_traversal` `exit 1 / path_escape FAIL`. `admission.enforcement` states only "observed denial outside writable roots". That is true but incomplete: the sandbox does **not** confine writes to the nominal W path.
*Required:* state that containment is provided by the target's own path guard, not by the sandbox, and record both the ALLOWED and DENIED observations.

### F-CR-12 — Candidate identity binds the manifest, not the code — **N**
`evidence[].candidate_sha256 == 8723e0ba… == sha256(candidate-v1.json)`. `candidate-v1.json` also carries `aggregate_sha256: 6ee85817…` which nothing checks, and the code hash `362ffb53…` exists only inside the manifest. `check_result` (`validate.py:489-512`) compares the manifest's digest, so a code swap that leaves the manifest untouched would not be detected.
*Required:* verify manifest → file digests (and the aggregate) in the result path, and make `candidate_sha256` denote the code, not the manifest document.

### F-CR-13 — Oracle freeze is self-declared — **N**
`acceptance.json` is `status: FROZEN` with `frozen_by: "owner-delegation MP-R3; independently re-extracted by context-isolated source reviewer"`, but there is no protected preimage ref/hash and no reviewer receipt (F-CR-02). `required-machine-tests.json` has `candidate_sha256: null`. MP W38 requires a trusted reviewer to compare against a protected preimage before a (re)freeze is accepted.
*Required:* record the preimage ref + hash and the reviewer receipt that authorised the freeze.

## 5. What is actually sound (do not re-litigate)

- POS comparator is genuinely independent: `p01_oracle.py` decodes bytes, normalises CRLF, rejects residual CR, splits on LF, drops one trailing empty segment, and counts `str.strip()` non-blank; it does not import the target. All 7 fixture cases reproduce.
- The 7 frozen positive tuples match the blueprint §6.9 JSON and the slice §5.9 JSON.
- `REQ-001..007` and `ACC-001..007` set parity is exact; no requirement is re-declared in the plan.
- The known-bad candidate exists (`v0-buggy`, `file_stats.py` `706bc20d…`) and `repair_attempts[0]` records a real RCA ("empty file special-cased to one line, CRLF not normalised") with `IMPROVED`.
- `claim: "IMPLEMENTED"` with `qualification: null` is not an overclaim; the overclaim is the pre-filled review PASS.

## 6. Defects outside this review's authority

- The validator gap that permits F-CR-01/02 (no receipt-existence, identity-separation, or chronology check in `require_review`) is a `tools/validate.py` contract defect, not a P01 run defect; it needs its own change with calibration.
- Whether T01 scoped freeze exists in a form the admission prerequisite can cite was not established from the files under `delivery/`; this review did not treat the MP string as a T01 freeze.

## 7. Claim ceiling judged lawful

| Claim | Lawful now? | Basis |
|---|---|---|
| design candidate | yes | artefacts exist |
| PI_READY | **no** | PI PASS has no receipt and predates the baseline (F-CR-02) |
| PREDEV_READY | **no** | contract PASS is a pre-filled placeholder (F-CR-01) |
| EXECUTION_ADMITTED | yes (delegated, non-independent) | MP §0.2 D; `independent: false` recorded honestly |
| IMPLEMENTED | yes | code + tests exist; current `claim` value |
| VERIFIED (scope-bound) | **not yet** | blocked by F-CR-03/04/05/06 (symlink PASS, attribution, oracle gap, wrong root) |
| QUALIFIED | **never for this run** | `engineering-contract §4`, `validate.py:535` refuse non-independent receivers |
| RELEASED / PRODUCTION_VERIFIED | **never** | requires external authority not present |

**Maximum lawful ceiling after the blocking findings are closed and re-reviewed with real evidence: `VERIFIED`, scope-bound to `p01-file-stats` on this host. Maximum right now: `IMPLEMENTED`.** No combined / full-MVP claim follows from P01 under any reading of these artefacts.

## 8. Conditions to close this review as PASS

1. Remove or replace `reviews[0]` and `reviews[1]` with real, receipt-backed reviews written after the evidence they judge (F-CR-01/02).
2. Symlink result becomes `NOT_EXECUTED`/`UNKNOWN` + HOLD, or is executed against a real link (F-CR-03).
3. Rebuild `ovqp_plan` attribution from the baseline ACC↔REQ map and re-derive coverage; ACC-002 must carry a REQ-002 receipt (F-CR-04).
4. Negative expected codes come from `acceptance.json`; add an explicit `network-request` case or remove that test (F-CR-05).
5. ACC-007 readback hashes the target root with a defined bytecode exclusion (F-CR-06).
6. Emit the 14-row A-disposition table (F-CR-07), and fill `context.head`/`dirty` (F-CR-08).
7. Fix rollback wording, session-bound expiry, duplicate `test_id`s, and the enforcement-readback summary (F-CR-09/10/11).

Re-review is `CONTRACT_REVIEW` again on the corrected run; RESULT_QUALIFICATION stays separate and still requires an isolated reviewer.