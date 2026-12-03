# Adapted method: systematic debugging

Status: `ADAPTED_METHOD_REFERENCE — UNPINNED_NOT_ADOPTED`. Origin: Superpowers
`systematic-debugging`. Paraphrased loop; no global bootstrap or forced TDD.

1. **Reproduce** with the frozen oracle; capture the exact failing case.
2. **Read the actual output** and the first failing invariant, not the symptom
   summary.
3. **State one hypothesis** about the cause, and the observation that would
   disprove it.
4. **Test the hypothesis** with the smallest probe.
5. **Fix the cause**, not the symptom. Keep the change minimal.
6. **Re-run the failing case**, then the affected regression set.
7. If attempt 2 shows no improvement, discard the hypothesis and redo RCA.
   Attempt 3 stops the strategy and records the checkpoint.

Never change the oracle or the acceptance to make the failure disappear.