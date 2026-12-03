# PI checklist (Requirements & Design)

Use only for a new or materially changed subject. Reuse an existing valid
baseline for local defects.

## Intake

1. Read the original goal and the original sources. Record exact locators and
   hashes; classify each as normative or support.
2. Separate decided from undecided. Ask only about ambiguity whose resolution
   changes scope, acceptance or risk.
3. Identify actors, jobs-to-be-done, outcome, non-goals and prohibitions.

## Requirements

- Stable IDs `REQ-NNN`; never reuse a retired ID.
- One responsibility per requirement; split instead of overloading.
- Every requirement cites at least one source and carries a disposition.
- `MUST` / `MUST NOT` / `SHOULD`; applicability is `APPLICABLE` or
  `NOT_APPLICABLE` with an approved reason and authority reference.
- Acceptance `ACC-NNN` is measurable or has a deterministic oracle.
- Every applicable requirement has at least one hard acceptance and a
  `verifies` trace link.

## Design

- Architecture summary, boundaries and data flow in concrete terms.
- Quality constraints that a test can observe.
- Technology decisions with state `ADOPT / REUSE / EXCLUDE / CONDITIONAL /
  DEFERRED`; no unpinned dependency.
- Deliverables, dependencies, rollback requirements and expected evidence.

## Honesty

- Do not write `PI_READY` into the baseline. That requires an independent
  review PASS bound to the exact bytes.
- Do not invent source content. If a source is missing, mark the affected
  requirement HOLD.
- Do not turn an optional improvement into a MUST.

## Output

`baseline.json` validating with:

```sh
python tools/validate.py baseline --file baseline.json --root .
```