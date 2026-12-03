# Adapted method: engineering review criteria

Status: `ADAPTED_METHOD_REFERENCE — UNPINNED_NOT_ADOPTED`. Origin: gstack
`plan-eng-review`. Paraphrased criteria only; no gate ledger, no ship step, no
global hooks are adopted.

## Criteria

1. **Boundary**: what crosses in and out; what is trusted.
2. **Data flow**: where truth lives; how it is copied; where it can diverge.
3. **Failure**: what happens on bad input, missing dependency, partial write.
4. **Compatibility**: existing callers, schemas and behaviour.
5. **Operability**: logs, readback, recovery, cost.
6. **Testability**: can each claim be observed without reading the author's mind.
7. **Simplicity**: is any component doing a second job.

## Use

Apply once per responsibility, inside the PI or OAEA review. Do not create a
second review ledger, a STOP gate, or an autonomous ship action.