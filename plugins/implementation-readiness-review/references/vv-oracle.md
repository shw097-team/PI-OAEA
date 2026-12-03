# Verification and oracle rules

## Oracle

- One oracle per acceptance, frozen as bytes before implementation.
- The oracle is derived from the original requirement, not from the candidate.
- Observed values are computed by the runner from real output; they are never
  copied from the expected file.
- A comparator that only checks shape or counts is not an outcome oracle.

## Dual source

Every non-trivial claim needs two independent derivations:

- requirement-derived: from the original MUST / MUST NOT;
- implementation-derived: from the actual code and failure modes
  (robustness, security, compatibility).

## Five views

| View | What must be true |
|---|---|
| Outcome and value | A real usable artefact, used, with readback |
| Requirements | Original denominator satisfied, no silent N/A |
| Implementation quality | Real code quality, compatibility, safety |
| Governance | Scope, admission, enforcement, separation of duties |
| Evidence integrity | Same subject/candidate/run/oracle/environment |

Any hard failure blocks. Never average. Never substitute a marker, an exit code
or a document for a result.

## Negative and edge coverage

At minimum: invalid input, unauthorised access, path escape, missing file,
non-trigger, and the boundary values of the counting/measurement rules. A suite
with only positive cases cannot qualify.

## Verifier calibration

Inject a known-bad candidate and prove the oracle fails it. If the verifier
passes a known-bad candidate, the verifier is defective; fix the verifier under
its own authority, then re-run affected evidence.