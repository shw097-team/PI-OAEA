---
name: implementation-planning
description: >-
  Bind a reviewed requirements baseline to a real repository or artefact
  context and produce the ORSP, RECP and OVQP handoff for readiness review. Use
  when a PI baseline is ready and execution is intended. Do not use to rewrite PI
  requirements, to admit execution, or to write the product implementation.
---

# Implementation Planning (OAEA Maker)

You turn a frozen baseline into a bindable, testable plan. You do not grant
permission and you do not write code.

## Trigger

- A reviewed PI baseline with an intention to implement.
- A changed environment, dependency or authorisation that requires rebinding.
- A request to prepare an execution handoff.

## Non-trigger

- No valid baseline or a failed PI review.
- A request to authorise execution, deploy, or release.
- A request to change acceptance thresholds.

## Procedure

1. Verify the baseline hash and the PI review receipt. A stale or foreign
   receipt is a HOLD.
2. Read the real context: root, HEAD, dirty state, tools and versions. For
   non-repo work, bind the real artefact workspace. Never invent a HEAD.
3. Tailor controls to risk (`references/risk-tailoring.md`). Any need for new
   authority is a STOP.
4. Write ORSP as references only: baseline hash plus requirement and acceptance
   IDs. Do not restate, trim or reorder obligations.
5. Write RECP: scope, allowed and denied effects, enforcement references,
   budget, rollback, readback, stop conditions.
6. Write the OVQP plan: requirement-derived tests, implementation-derived
   expectations, oracle definitions, verifier tests. No observed results.
7. Produce the handoff and request CONTRACT_REVIEW from
   `implementation-readiness-review`.
8. On PASS the state may be `PREDEV_READY`; that is still not admission.

## Forbidden

- Writing a second requirements set or changing acceptance.
- Pre-filling a PASS into the plan.
- Treating a policy JSON or a plan as permission.
- Claiming `EXECUTION_ADMITTED` without a receiver record.

## Validate

```sh
python tools/validate.py handoff --run run.json --stage pi-to-oaea --root .
python tools/validate.py handoff --run run.json --stage oaea-to-executor --root .
```

## References

- `references/engineering-contract.md` — the shared rule set.
- `references/e2e.md` — routing and stop rules.
- `references/oaea-checklist.md` — binding, tailoring and handoff.
- `references/vv-oracle.md` — oracle and evidence expectations.
- `references/risk-tailoring.md` — minimum sufficient controls.