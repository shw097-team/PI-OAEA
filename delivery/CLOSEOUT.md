# CLOSEOUT — PI-OAEA MVP construction (2026-12-04)

Status: **PRODUCT_HOLD at the acceptance boundary; working implementation delivered.**
The four plugins, the shared machine contract, the P01 target and a real P02
brownfield pilot exist and were executed. The P01 run is `IMPLEMENTED` with
19/19 real receipts; it is **not** `VERIFIED` or `QUALIFIED` because the PI
review was contested and no independent receiver admitted the run.

## 1. Identities

| Artifact | Locator | SHA-256 |
|---|---|---|
| Active MP r3 | `delivery/MP/PI-OAEA_MVP_OAEA-MP_v2026.12.03-r3.md` | `05cf62f75ed6dde828238716e622124857007fa7d5178221715ca097b0cc9312` |
| Blueprint r3 (upper SPEC) | external read-only | `e78cf86fc55b74dc31f3bc00c30d29aa467a3fc263f812c045c2aa9a29d659bc` |
| Owner prompt r3 | external read-only | `cf8356f0b9831d0c25e897cd52e143e9c431f1b47b91a8b4b406fc8e6eff2ac9` |
| P01 baseline 0.2.0 | `tests/fixtures/baseline/p01-file-stats.json` | `3bff2024db8f56f74f8ecca75332389d2eb4791d19ce03e85d8a809bcf52a0bb` |
| Frozen oracle | `tests/fixtures/p01/acceptance.json` | `9c55ac08…` (current bytes, see `delivery/evidence/t05-p01/index.json`) |
| T01 freeze record | `delivery/T01_FREEZE.json` | `1a6039…5e0e` |
| Policy | `delivery/policy/owner-policy-p01.json` | `0790e9b5dbf5e9362bb88badea5f9041ecd345aa382bc885fbf8be4061ee96b8` |
| Run record | `delivery/runs/run-2026-12-04-p01/run.json` | rebuilt by `tests/build_run_record.py` |

## 2. What was actually built

- `shared/`: three JSON Schema families (baseline, run, owner-policy),
  `engineering-contract.md`, `e2e.md`, and eight reference notes.
- `tools/validate.py`: one validator with `baseline`, `handoff` (two stages),
  `admission`, `result`, `package` and the retained `preflight`/`verify-ref`
  integrity checks. Exit 0/1/2/3.
- `tools/package.py`: projects shared text into each package and records hashes.
- Four packages under `plugins/<slug>/` with real `SKILL.md` and references.
  All four pass `validate.py package` and are installed in the local Codex
  plugin cache (`pi-oaea-local`).
- `pilots/p01/target/`: a working read-only line-statistics skill.
- `tests/`: frozen oracle, trusted runner, 66 unit tests (1 host-limited skip),
  and hard-negative cases for the validator and package checks.
- `pilots/p02/`: a small brownfield app, its baseline tests, a real OpenSpec
  change (`add-note-updated-at`) validated strict, an applied delta, and six
  passing tests.

## 3. Task status

| Task | Status | Basis |
|---|---|---|
| T01 Source & decision freeze | **HOLD (scoped candidate)** | 0.2.0 baseline + T01-P01-001 record; PI review contested (PASS by one reviewer, FAIL by another on freeze authority) |
| T02 Native capability / PEP | PARTIAL | sandbox allow/deny observed; no independent receiver, no per-read PEP |
| T03 Shared contract & validator | **PASS (scoped)** | 3 schemas, 5 product checks + 2 stages, 38 validator tests, 66 total |
| T04 Four functional plugins | PARTIAL | four real packages validated and installed; session-level trigger not observed |
| T05 P01 vertical slice | **HOLD — IMPLEMENTED** | 19/19 real receipts incl. junction and known-bad; gates stop at PI review and admission |
| T06 Fixed external methods | HOLD | upstream methods unpinned (no network); references are CANDIDATE |
| T07 Brownfield SDD + pilots | PARTIAL | P02 executed; Spec Kit parity and P03 not executed |
| T08 Private packaging/install | PARTIAL | local marketplace install + remove/restore drill; no private account |
| T09 Surface E2E | NOT_EXECUTED | no fresh Chat/Work/Codex session verification |

## 4. Acceptance (A01–A14)

| ID | Status | Note |
|---|---|---|
| A01 | PASS | single owner, one delegation |
| A02 | PARTIAL | four packages installed; session trigger not proven |
| A03 | PARTIAL | four roles ran in subagents; not one native invocation |
| A04 | PARTIAL | no unnecessary stops; deny probes real |
| A05 | PARTIAL | PI review contested |
| A06 | PARTIAL | owner-delegation admission; no receiver |
| A07 | PARTIAL | RESULT review returned HOLD |
| A08 | PARTIAL | baseline reuse not exercised |
| A09 | PARTIAL | RED→repair→GREEN real; unknown-effect path not exercised |
| A10 | HOLD | methods unpinned |
| A11 | PARTIAL | local install/rollback; supply chain unqualified |
| A12 | HOLD | surfaces not tested |
| A13 | PARTIAL | no paired benchmark; no extra runtime added |
| A14 | PARTIAL | legacy denominator retained, not migrated |

## 5. Tests (TST-01–36)

Executed or exercised (PASS): 02, 03, 04, 07, 08, 09, 10, 11, 12, 14, 15, 17,
18, 19, 20, 28, 32, 35.
Partial: 01, 13, 16, 23, 26, 27, 30, 31, 34, 36.
Not executed: 05, 06, 21, 22, 24, 25, 29, 33.
The full 36-row matrix with original IDs and evidence columns remains in
`delivery/acceptance-tracking.md`; this table changes status, not denominator.

## 6. Evidence

- `delivery/evidence/t05-p01/summary-v1.json` — 19/19 PASS.
- `delivery/evidence/t05-p01/summary-v0-buggy.json` — known-bad FAIL on
  `P01-POS-empty`, `P01-NEG-bare-cr`, `P01-NEG-symlink`.
- `delivery/evidence/t05-p01/raw/` — one receipt per case with command, exit,
  stdout, input hash and requirement/acceptance mapping.
- `delivery/evidence/t05-p01/reviews/` — source review, PI review 0.1.0 (FAIL),
  PI review 0.2.0 delta (PASS), PI review 0.2.0 full (FAIL, the basis for HOLD),
  contract review r1 (FAIL), result qualification r1 (HOLD).
- `delivery/evidence/t02/host-enforcement.json` — allow/deny probes.
- `delivery/evidence/t03/regression.json` — validator/package/OpenSpec results.
- `delivery/evidence/t07/p02-pilot.json` — brownfield pilot.
- `delivery/evidence/t08/install.json`, `rollback-drill.json` — install/readback.
- `delivery/evidence/t05-p01/index.json` — hashes of all P01 evidence.

## 7. Claim ceiling

- Implemented and executed: P01 target, four packages, validator, tests,
  local install/rollback, P02 brownfield delta.
- Highest honest claim: **IMPLEMENTED, scope-bound to P01 on this host.**
- Not claimed: `PI_READY`, `PREDEV_READY`, `EXECUTION_ADMITTED`, `VERIFIED`,
  `QUALIFIED`, `RELEASED`, `PRODUCTION_VERIFIED`, three-surface MVP.

## 8. Open blockers

1. PI review contested: Zeno PASS on the eight 0.1.0 findings; Hegel FAIL on
   freeze authority, oracle edits after the freeze, and ACC-007 wording.
2. No independent receiver: `admission.independent = false`.
3. Host PEP is workspace-level only; no per-read isolation or per-run receiver.
4. T06 upstream methods unpinned; T09 surfaces not exercised.

## 9. Rollback

Restore `pilots/p01/target` from the copies named in `candidate-v1.json`,
remove `pilots/p01/candidates/v0-buggy`, delete
`delivery/evidence/t05-p01/workroot` and any `__pycache__`, and remove the
`pi-oaea-local` marketplace only if the owner wants the install undone
(`codex plugin remove <slug>@pi-oaea-local`, `codex plugin marketplace remove pi-oaea-local`).
## 10. Layer hygiene (2026-12-04)

- Layer matrix and promotion rules: `delivery/LAYERS.md`.
- Deleted as disposable: `delivery/evidence/t05-p01/workroot/`, all
  `__pycache__/`, the throwaway `delivery/evidence/t02/traversal.json` probe
  input (its observed result stays in `host-enforcement.json`).
- Kept as CANDIDATE: `pilots/p01/target/` and `pilots/p01/candidates/v0-buggy/`
  (the latter is known-bad calibration evidence, with a README).
- Marked read-only at the OS level: `tests/fixtures/p01/acceptance.json`.
- No PASS item is stranded outside `main`; the installed plugin cache matches
  the tracked `plugins/` bytes.
