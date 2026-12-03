# Adapted method: verification before completion

Status: `ADAPTED_METHOD_REFERENCE — UNPINNED_NOT_ADOPTED`. Origin: Superpowers
`verification-before-completion`. Paraphrased.

Before saying "done":

- Re-run the exact command you claim passed, in the current candidate state.
- Compare against the frozen expectation, not against your memory of it.
- Check the negative cases, not only the happy path.
- Check that the artefact is the one you measured (hash/version).
- Check readback of any external effect, and reconcile unknown effects.
- State the claim ceiling: what is verified, what is merely implemented, what
  is not tested.

A green test run with a stale candidate, a foreign receipt or an unknown effect
is not verification.