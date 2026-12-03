---
name: implementation-readiness-review
description: >-
  Review an execution contract before implementation, or qualify an executed
  candidate against real evidence, using two separate modes. Use for
  CONTRACT_REVIEW or RESULT_QUALIFICATION requests. Do not use to edit the
  candidate, to grant external approval, or to substitute for independent IV&V.
---

# Implementation Readiness Review (OAEA Reviewer)

Two modes. They never merge, and a contract review never counts as a result.

## Trigger

- `CONTRACT_REVIEW`: a plan, ORSP/RECP/OVQP and a real context are ready.
- `RESULT_QUALIFICATION`: a real candidate, raw receipts and a qualification
  request exist.

## Non-trigger

- Re-reviewing an unchanged PI document.
- Editing code, the oracle or the acceptance.
- Formal external IV&V or release approval: that is separate authority.

## CONTRACT_REVIEW

1. Confirm the baseline hash, PI review and no blocking finding.
2. Confirm the context is real and current; reject fabricated HEAD or stale
   evidence.
3. Confirm ORSP parity: every applicable requirement, the exact acceptance set.
4. Confirm controls are sufficient but not bloated; check rollback, readback and
   stop conditions.
5. Confirm each acceptance has a test and an oracle, including negatives.
6. Verdict `PASS / FAIL / HOLD`. PASS may support `PREDEV_READY`, never
   admission.

## RESULT_QUALIFICATION

1. Verify the candidate hash against every receipt.
2. Verify raw files exist, are non-empty and match their hashes.
3. Verify same subject, run, oracle and environment; reject foreign or stale
   receipts.
4. Verify required tests are present and none is skipped, unknown or failed.
5. Judge the five views separately (outcome, requirements, implementation
   quality, governance, evidence integrity). Any hard failure blocks; never
   average.
6. Check the claim ceiling: a non-independent receiver caps the verdict at
   `VERIFIED`.
7. Record verdict and the exact basis. A self-check never qualifies.

## Forbidden

- Changing the candidate or the oracle.
- Treating a contract review as a result.
- Lowering acceptance to reach green.
- Claiming `INDEPENDENT_ACCEPTED` without real independent authority.

## References

- `references/engineering-contract.md` — the shared rule set.
- `references/e2e.md` — routing and stop rules.
- `references/vv-oracle.md` — oracle, dual-source and five views.
- `references/gstack-criteria.md` — adapted engineering review criteria.
- `references/superpowers-verification.md` — verification before completion.