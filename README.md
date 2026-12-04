# PI-OAEA — working MVP implementation, acceptance on HOLD

This repository now contains a working implementation of the PI-OAEA Spec-Driven
Engineering Stack: four plugins, three schema families, one validator, a real
P01 vertical slice, and a P02 brownfield pilot. Acceptance is on **HOLD** at the
governance boundary; see `delivery/CLOSEOUT.md`.

## What exists

| Path | Purpose |
|---|---|
| `shared/` | engineering contract, E2E routing, three JSON schemas, references |
| `tools/validate.py` | one validator: baseline, handoff (2 stages), admission, result, package |
| `tools/package.py` | projects shared text into the four packages, records hashes |
| `plugins/` | `requirements-and-design`, `requirements-and-design-review`, `implementation-planning`, `implementation-readiness-review` |
| `pilots/p01/target/` | working read-only line-statistics skill (P01) |
| `pilots/p02/` | brownfield sample with a real OpenSpec change |
| `tests/` | frozen oracle, runner, 66 tests, hard-negative cases |
| `delivery/` | MP r3, CLOSEOUT, HANDOFF, policy, run record, evidence |

## Quick verification

```sh
python -m unittest discover -s tests -v
python tools/validate.py baseline --file tests/fixtures/baseline/p01-file-stats.json --root .
python tools/validate.py package --dir plugins/requirements-and-design --shared shared
python tests/run_p01.py --label v1
openspec validate pi-oaea-mvp-skeleton --strict
```

Expected: 66 tests pass with 1 host-limited skip; baseline and package checks
PASS; P01 runner 19/19 PASS; OpenSpec strict valid.

## Honest status

- Implemented and executed: four packages, validator, P01 target with 19 real
  receipts (including a real NTFS junction refusal and a known-bad RED/GREEN
  calibration), P02 OpenSpec delta, local plugin install and rollback drill.
- Not claimed: `PI_READY`, `PREDEV_READY`, `QUALIFIED`, `VERIFIED`, release, or a
  three-surface MVP. The PI review is contested, the receiver is an owner
  delegation rather than an independent service, and T06/T09 prerequisites are
  unavailable on this host.

## Control documents

- Active MP: `delivery/MP/PI-OAEA_MVP_OAEA-MP_v2026.12.03-r3.md` (`FINAL_ACTIVE`).
- Closeout: `delivery/CLOSEOUT.md`; recovery: `delivery/HANDOFF.md`.
- Freeze: `delivery/T01_FREEZE.json`; policy: `delivery/policy/owner-policy-p01.json`.
- Run: `delivery/runs/run-2026-12-04-p01/run.json`.
- Layers/promotion: `delivery/LAYERS.md`.

Original source copies, if present under `docs/sources/`, stay local and are
git-ignored; they are not part of the public export.