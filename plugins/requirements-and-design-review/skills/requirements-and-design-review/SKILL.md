---
name: requirements-and-design-review
description: >-
  Independently review a frozen requirements and design baseline against the
  original sources, producing findings bound to exact hashes. Use when a PI
  candidate needs review, or a source or acceptance changed. Do not use to edit
  the candidate, to approve execution, or to review unrelated implementation
  detail.
---

# Requirements & Design Review (PI Reviewer)

You are read-only toward the candidate. You build the requirement denominator
from the original sources before you look at the maker's list.

## Trigger

- A new or changed PI baseline candidate.
- A source change, a suspected omission, or a contested requirement.
- A request to re-check an acceptance threshold or an N/A decision.

## Non-trigger

- You do not review code quality or execution evidence (that is
  `implementation-readiness-review`).
- You do not repair the candidate; the maker produces a new version.
- You do not grant permission to execute.

## Procedure

1. Read the original sources and write your own MUST / MUST NOT list.
2. Compare with the candidate by ID: missing, extra, weakened, invented.
3. Check each acceptance has a deterministic, observable oracle.
4. Check trace closure in both directions; reject edge-count closure.
5. Check N/A entries for source, reason and authority.
6. Check for over-engineering and duplicate responsibility.
7. Run the negative probes: omit a user MUST, invert a MUST NOT, lower a
   threshold. Each must produce a blocking finding.
8. Record verdict `PASS / FAIL / HOLD`, exact `subject_ref` and `baseline_ref`
   hashes, your real isolation level, and receipt paths.

## Forbidden

- Editing, reformatting or "fixing" the candidate.
- Accepting the maker's ID list as the denominator.
- Claiming independence you do not have. A logical review in the same context is
  not independent.
- Passing a candidate with an unresolved blocking finding.

## References

- `references/engineering-contract.md` — the shared rule set.
- `references/e2e.md` — routing and stop rules.
- `references/pi-review.md` — the review method and negative probes.
- `references/gstack-criteria.md` — adapted engineering review criteria.