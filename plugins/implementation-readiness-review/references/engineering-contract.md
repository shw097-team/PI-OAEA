# PI-OAEA engineering contract (single operational projection)

This is the shared rule set for the four PI-OAEA skills. It is not a second
specification writer: the PI baseline in `baseline.json` holds the semantics,
and every downstream artefact references that baseline by hash.

## 1. Roles

| Role | Owns | Never does |
|---|---|---|
| Owner / issuer | policy, scope, material change, external authority | step-by-step scheduling |
| PI Maker (`requirements-and-design`) | source-bound baseline candidate | declare its own review PASS or PI_READY |
| PI Reviewer (`requirements-and-design-review`) | independent requirement denominator, findings | edit the reviewed candidate |
| OAEA Maker (`implementation-planning`) | context binding, ORSP/RECP/OVQP, handoff | admit execution or write code |
| OAEA Reviewer (`implementation-readiness-review`) | CONTRACT_REVIEW, RESULT_QUALIFICATION | alter candidate, oracle or acceptance |
| Executor | scoped implementation, tests, readback | change acceptance or protected oracle |
| Actual Receiver | ADMIT/DENY/HOLD with scope and expiry | be replaced by a validator or a prompt |

## 2. One baseline, many views

- The baseline is frozen as bytes; its identity is `sha256` of those bytes.
- ORSP, plans, reviews and results reference `{subject_id, version, sha256}`.
- Never re-declare a requirement in a plan. Never summarise away an ID.
- Any change to an applicable MUST/MUST NOT, acceptance or oracle creates a
  new baseline version and invalidates dependent reviews and evidence.

## 3. Machine contracts

Three families only: `shared/schemas/baseline.schema.json`,
`run.schema.json`, `owner-policy.schema.json`.

One validator: `tools/validate.py` with five product checks plus two bootstrap
checks:

```sh
python tools/validate.py baseline --file <baseline.json> --root .
python tools/validate.py handoff --run <run.json> --stage pi-to-oaea --root .
python tools/validate.py handoff --run <run.json> --stage oaea-to-executor --root .
python tools/validate.py admission --run <run.json> --policy <policy.json> --root .
python tools/validate.py result --run <run.json> --root .
python tools/validate.py package --dir <package> --shared shared
```

Exit codes: `0` PASS, `1` FAIL, `2` HOLD, `3` ERROR. Check order is always
`schema_version -> schema -> exact refs/identity -> authority/coverage ->
state/evidence`. A validator PASS is machine integrity only. It does not grant
permission, prove product value, or replace a reviewer.

## 4. Lifecycle and claim ceiling

`PI_READY -> PREDEV_READY -> EXECUTION_ADMITTED -> IMPLEMENTED -> VERIFIED ->
QUALIFIED`. `RELEASED` / `PRODUCTION_VERIFIED` require separate external
authority and are never inferred.

| Evidence you actually hold | Maximum claim |
|---|---|
| design files written | design candidate |
| PI review PASS bound to the frozen baseline | PI_READY |
| contract review PASS with real context | PREDEV_READY |
| receiver ADMIT with scope and expiry | EXECUTION_ADMITTED |
| code and tests exist | IMPLEMENTED |
| raw evidence, same candidate and oracle | VERIFIED (scope-bound) |
| all five views PASS with real isolation | QUALIFIED (scope-bound) |
| external approval and readback | RELEASED / PRODUCTION |

`QUALIFIED` with a non-independent receiver is refused by the validator: the
maximum becomes `VERIFIED`.

## 5. Evidence identity

Every receipt carries `subject_ref`, `run_id`, `candidate_sha256`,
`environment_ref`, `oracle_id`, `test_id`, `producer`, `observed_at`, `raw_ref`
and `result`. Result values are `PASS`, `FAIL`, `UNKNOWN`, `NOT_EXECUTED`.
`FAIL` blocks; `UNKNOWN` and `NOT_EXECUTED` hold. Exit code 0 from a tool is
not a result unless the oracle also observed the expected output.

## 6. Five qualification views (all applicable must be PASS)

1. Outcome and value — a real usable result, not a marker.
2. Requirements conformance — original denominator, not the maker's summary.
3. Implementation and architecture quality — real code and compatibility.
4. Governance — real scope, admission, enforcement, separation of duties.
5. Evidence integrity — same subject, candidate, run, oracle, environment.

Any single FAIL, MISSING, STALE, FOREIGN or UNKNOWN view blocks promotion.
Views are never averaged.

## 7. Repair loop (bounded)

Locate the first failing invariant, run RCA, make the smallest sufficient
change, re-admit when scope or authority changed, retest only what the change
affects. Attempt 2 without improvement forces a new RCA; attempt 3 stops the
strategy. Never edit the oracle or acceptance to get green.

## 8. Protected artefacts

Acceptance, frozen expected values, oracle code and the verifier are written
once by the authorised owner/reviewer and then read-only to the maker and the
executor. If a defect is in the oracle, stop and raise it as an oracle change
with independent calibration; do not patch it silently.

## 9. Stop conditions

Stop only the affected scope when: an external effect is unauthorised; an
upstream semantic change needs its own CR; a genuinely external authority is
missing; or the host cannot provide a required capability and no in-scope
repair exists. Everything else is an engineering decision for the Main agent.