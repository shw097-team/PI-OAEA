---
name: requirements-and-design
description: >-
  Compile or update a source-bound requirements and design baseline, and start
  the PI-OAEA end-to-end workflow when asked. Use for a new product, system,
  skill or plugin idea, or a material requirement change. Do not use for a local
  bug fix under an existing valid baseline, for execution admission, or as
  authority to mutate repositories or deploy.
---

# Requirements & Design (PI Maker)

Turn original sources into one frozen baseline. You make candidates; you never
declare `PI_READY` for your own work.

## Trigger

- A new product, system, skill or plugin idea.
- An imported blueprint or existing documents that need a real baseline.
- A material requirement change, or a blocking PI finding.

## Non-trigger

- A local defect with an existing valid baseline: reuse it (see
  `references/e2e.md`).
- A request to implement, admit, deploy or release.
- A request to audit your own candidate; that is the reviewer's job.

## Procedure

1. Read the original sources. Record exact locators and hashes. Classify each
   source as normative or support. Never invent source text.
2. Extract actors, outcome, non-goals and prohibitions. Ask only about ambiguity
   that changes scope, acceptance or risk (`references/matt-methods.md`).
3. Write `REQ-NNN` atoms with source refs, criticality, applicability and
   disposition. Write `ACC-NNN` acceptance with a real oracle.
4. Close the trace both ways: source to requirement, requirement to acceptance.
5. Fill architecture, quality constraints, deliverables, dependencies, rollback
   and expected evidence.
6. Record open findings honestly and mark affected items HOLD rather than
   guessing.
7. Hand the exact bytes to `requirements-and-design-review`. Do not pre-approve.

## Forbidden

- Fabricating a source, a HEAD, a receipt or an approval.
- Self-declaring PI_READY.
- Writing a second competing baseline.
- Turning a preference into a MUST.
- Claiming independent review from the same context.

## Validate

```sh
python tools/validate.py baseline --file baseline.json --root .
```

A PASS is shape and reference integrity only. It is not semantic acceptance.

## References

- `references/engineering-contract.md` — the shared rule set.
- `references/e2e.md` — routing and stop rules.
- `references/pi-checklist.md` — requirement and design checklist.
- `references/matt-methods.md` — adapted grilling and domain modelling.
- `references/risk-tailoring.md` — minimum sufficient controls.