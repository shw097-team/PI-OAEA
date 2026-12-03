# PI-OAEA end-to-end routing

One Main agent drives the whole task. The four skills are responsibilities, not
four manual switches.

## Route

1. **Goal arrives.** If a valid baseline exists for the same subject and only a
   local defect is requested, reuse it and go to step 4. Otherwise run
   `requirements-and-design`.
2. **PI review.** `requirements-and-design-review` reads the original sources
   and the exact candidate; it must build the denominator first. Only a PASS
   bound to the baseline hash permits `PI_READY`.
3. **Binding and plan.** `implementation-planning` reads the real context
   (root, HEAD, dirty state, tools), then produces ORSP references, RECP
   controls and the OVQP plan. `implementation-readiness-review` runs
   CONTRACT_REVIEW. No plan field may contain an observed result.
4. **Admission.** The receiver records ADMIT with scope, expiry and enforcement
   readback. Without it, no target mutation. A validator PASS is not admission.
5. **Implementation.** The executor writes inside the admitted scope, runs the
   requirement-derived tests and the implementation-derived tests, and keeps
   raw receipts.
6. **Known-bad calibration.** Inject a reversible defect into an isolated
   candidate, observe RED with the same frozen oracle, do RCA, repair, produce a
   new candidate identity, re-test.
7. **Result qualification.** `implementation-readiness-review` in
   RESULT_QUALIFICATION mode judges the five views on real raw evidence. A
   context-isolated reviewer is required; self-check never qualifies.
8. **Delivery and rollback.** Save the candidate, receipts and readback; remove
   only this run's effects; leave other work untouched.

## Native composition vs projection

Prefer one native invocation that routes between the four skills. If the host
cannot demonstrate native cross-plugin routing, a same-source `ROLE_PROJECTION`
is allowed only with real invocation records for each role; record
`ROLE_PROJECTION`, never `NATIVE_CROSS_PLUGIN`. If neither holds, keep the
scoped standalone claim and HOLD the combined claim.

## Stop rules

- Missing admission, missing policy scope, or expired grant: stop mutation.
- Unknown external effect: reconcile by readback before any retry.
- Budget exhausted or third identical repair failure: stop the strategy, keep
  the checkpoint.
- Never switch to the four skills by hand to fake an automated E2E.

## Handoff stages

`pi-to-oaea` requires: frozen baseline, PI review PASS on the same hash, ORSP
referencing that baseline only.

`oaea-to-executor` adds: real context currentness, CONTRACT review PASS, exact
acceptance coverage, policy validity. It still does not admit execution.