## Context

The Owner authorized reversible W-local work and a separate private GitHub
delivery. The three parent source hashes exactly match the MP. This is a
derived change view; the originals remain the sole acceptance baseline.

Two real native subagents performed source and Host reviews in parallel.
Their reviews are logical reviews, not PEP-isolated IV&V.

## Goals / Non-Goals

Goals: make progress without invented admission; preserve reproducible evidence;
resume at the first genuinely unmet invariant.

Non-goals: a new runtime, Unified plugin, full T06–T09, source cutover, global
provisioning repairs, production or public publication.

## Decisions

1. Use installed OpenSpec 2.0.0 and `init --tools none`; redirect mutable
   configuration and temporary paths into W.
2. Keep the entire original denominator. Deferred and NOT_EXECUTED are not N/A.
3. Use W-local diagnostic profiles and harmless sentinels; do not weaken the
   profile to get a green result.
4. Keep native backend-startup errors as failures. Sentinel immutability without
   script execution is not a denied-operation test.
5. Stop the unavailable provisioning strategy after bounded RCA and retry.
   Do not perform T03–T05 construction across the failed T01/T02 dependencies.
6. Separate delivery status from engineering qualification. A private push of
   partial evidence does not make the product qualified.

## Risks / Trade-offs

- Native provisioning unavailable → Host-owner repair outside this task scope.
- Public Skills files now present → internal hash parity can be checked, but
  provenance, missing referenced approval and redistribution rights remain open.
- Task reports are ordinary durable checkpoints → not a durable provider lease.
- Shared outer writable scope → agent role labels do not establish SoD.

## Migration Plan

No formal migration. Preserve all legacy assets. Revalidate current source,
profile, approval/expiry/budget and affected evidence after Host repair.
Run actual allow/deny/readback before admitting any dependent construction.
