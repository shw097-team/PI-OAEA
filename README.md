# PI-OAEA — construction checkpoint, not an MVP

## Primary active MP

- Sole active control: `delivery/MP/PI-OAEA_MVP_OAEA-MP_v2026.12.03-r3.md`
  (`FINAL_ACTIVE`). Exact SHA-256 and bytes are in `delivery/MP_ENTRY.md`
  and `delivery/MP/MP_FINALIZATION_RECEIPT.json`.
- r2 is historical read-only; do not use it as a competing entry.
- Product engineering remains **FAIL_CLOSED / HOLD**. MP acceptance is not
  product acceptance.
- Entry: `delivery/MP_ENTRY.md`; audit:
  `delivery/MP/MP_AUDIT_EVIDENCE_v2026.12.03-r3.md`.


**FAIL_CLOSED / HOLD. No usable four-plugin product or P01 outcome has been
qualified.** T01/T02 are partial; T03–T05 were not started across the failed
native Host-admission gate.

The requested MP was consumed and actual local preflight performed. The native
Windows sandbox could not reach its required app-runtime provisioning service.
No diagnostic script execution or protected-path denial has been proven.

See `delivery/CLOSEOUT.md` for actual evidence and full original denominators,
and `delivery/HANDOFF.md` for precise recovery requirements and the MVP-r2
readback matrix. `openspec/changes/pi-oaea-mvp-skeleton` is a real validated
construction change, not a second acceptance authority.

Original source copies remain local under `docs/sources/` and are excluded
from export. `docs/source-index.json` records their exact hashes and original
locators. No legacy plugin was modified or disabled.

Do not run the Pilot or claim admission based on these files.

## Authorized public checkpoint delivery

The human explicitly authorized delivery to the existing PUBLIC repository
`shw097-team/PI-OAEA` after its visibility was read back. This authorization
supersedes only the earlier private-target delivery restriction. No repository
settings are changed. Engineering remains HOLD, not MVP/release acceptance.
See `delivery/PUBLIC_DELIVERY.md` and the current
`delivery/evidence/delivery-target/status.json`.
Earlier personal-repository creation failures are preserved historical evidence,
not a current claim that this organization repository lacks push access.


Verified public checkpoint: [`4924c21bf59aa7d11a77abb5be416166d73141b5`](https://github.com/shw097-team/PI-OAEA/commit/4924c21bf59aa7d11a77abb5be416166d73141b5), `main`.
API/Git refs and both delivery-report blobs matched. A final reporting update
is subsequently pushed and read back; its exact SHA is in the external final
receipt, not recursively embedded into itself. Engineering remains HOLD.
