# Artifact layers and promotion state (2026-12-04)

One artifact, one layer. A PASS on a machine check does not move an artifact
between layers; promotion needs the stated authority.

## Layers

| Layer | Meaning | Location |
|---|---|---|
| PRIMARY | shipped on `main`, consumed by users/tests | `plugins/`, `shared/`, `tools/`, `tests/`, `pilots/`, `delivery/` |
| FROZEN | immutable acceptance/oracle bytes | `tests/fixtures/p01/acceptance.json`, `tests/fixtures/baseline/p01-file-stats.json` (0.2.0), `delivery/T01_FREEZE.json` |
| CANDIDATE | implemented but not admitted/qualified | `pilots/p01/target/` (P01 target), `pilots/p01/candidates/v0-buggy/` (known-bad calibration), baseline 0.2.0 disposition |
| DISPOSABLE | regenerable, never shipped | `delivery/evidence/t05-p01/workroot/`, `__pycache__/`, `W/.local/p01-reparse-fixture/` |
| EXCLUDED | must not be published | `docs/sources/` (git-ignored), credentials outside W |

## Promotion matrix

| Item | Machine state | Layer now | Promoted? | Blocking condition |
|---|---|---|---|---|
| `shared/` 3 schemas + contract | validator/tests PASS | PRIMARY | yes (main) | none |
| `tools/validate.py`, `tools/package.py` | 38 tests PASS | PRIMARY | yes (main) | none |
| Four plugin packages | package PASS x4, installed, hashes match | PRIMARY + installed | yes (main + local cache) | session trigger not observed (T09) |
| P01 target skill | 19/19 receipts PASS | CANDIDATE (pilot) | **no** | PI review contested, no receiver |
| P01 baseline 0.2.0 | schema/trace PASS | FROZEN candidate | **no** (PI HOLD) | PI conflict, freeze authority |
| P01 oracle | frozen, executed | FROZEN | yes (as test oracle) | freeze record binds no oracle hash (open finding) |
| Run record | `IMPLEMENTED` | CANDIDATE | no | no PI/CONTRACT/QUALIFICATION |
| P02 OpenSpec change | strict valid, tests 6/6 | PRIMARY (pilot) | yes (main) | T07 full not claimed |
| v0-buggy candidate | calibration FAIL evidence | CANDIDATE (known-bad) | n/a | kept only as RED evidence |
| Workroot / pycache | regenerable | DISPOSABLE | n/a | deleted in hygiene pass |
| Reparse fixture | real junction | DISPOSABLE | n/a | recreated with `mklink /J` when needed |

## Rules applied

1. Only `main` content is delivered; local cache is an installation, not a source.
2. A frozen oracle is never "promoted" by a PASS; it is frozen by a ratification
   record and stays immutable.
3. A working implementation with a contested review stays CANDIDATE; it is not
   moved to PRIMARY just because tests are green.
4. Disposable paths are git-ignored and deleted after the run that used them.