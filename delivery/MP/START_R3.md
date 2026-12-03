# PI-OAEA MP r3｜Direct Start Card

**Use this card only with the exact MP bytes below.**

| Item | Value |
|---|---|
| MP | `delivery/MP/PI-OAEA_MVP_OAEA-MP_v2026.12.03-r3.md` |
| MP SHA-256 | `05cf62f75ed6dde828238716e622124857007fa7d5178221715ca097b0cc9312` |
| MP bytes | 94,588 |
| Audit | `delivery/MP/MP_AUDIT_EVIDENCE_v2026.12.03-r3.md` |
| Audit SHA-256 | `59ba6d2e3c7d22e543e64a7fc41bec2eadc1c73ec9a2cb3e5b741da245e79a80` |
| Owner authorization | `PI-OAEA_MVP_OAEA-MP_FINALIZATION_THIN_PROMPT.md` |
| Authorization SHA-256 | `08b78649a65a7ff1736564cab8fa4ff95b30bf3ee9fb89b3a9cb13755f0eb9d8` |
| Active scope | T01–T05 (P01 preferred); T06–T09 auto-continue only when §6.5 holds |
| Product status | `PRODUCT_HOLD`; MP acceptance is not product acceptance |

## Paste this to the agent

```text
Read and execute:
  C:\Projects\Agent_Workspace\PI-OAEA_Workspace\PI-OAEA\delivery\MP\PI-OAEA_MVP_OAEA-MP_v2026.12.03-r3.md
Verify SHA-256 = 05cf62f75ed6dde828238716e622124857007fa7d5178221715ca097b0cc9312.

Start at MP §5.0 Recovery 0. Then follow §3 lanes and §5/§6.
Authorization envelope: A READ / B CANDIDATE / C LOCAL_EXEC are executable now.
D SCOPED_E2E requires T01 scoped + T02 actual PEP/Receiver admission.
E EXTERNAL is limited to the authorized public repo in MP §9.3.

Do not ask for a second approval of this MP. Do not rebuild r2 or a PATCH.
Stop only the affected scope on the four exceptions in MP §3.6.
Complete §9.2 CLOSEOUT/HANDOFF increment and §9.3 delivery when applicable.
Do not claim T03-full, four functional packages, P01, T06–T09, three surfaces,
IV&V, release, or production without actual evidence.
```

## First readback (PowerShell)

```powershell
$W = 'C:\Projects\Agent_Workspace\PI-OAEA_Workspace'
$R = Join-Path $W 'PI-OAEA'
Set-Location -LiteralPath $R
git rev-parse HEAD
git status --porcelain=v1 --untracked-files=all
$env:TEMP = Join-Path $W '.local\tmp'; $env:TMP = $env:TEMP
$env:OPENSPEC_TELEMETRY = '0'; $env:DO_NOT_TRACK = '1'; $env:CI = 'true'
openspec validate pi-oaea-mvp-skeleton --strict --json --no-interactive
```

## Stop / reopen

- Stop only the affected lane when MP §3.6 applies.
- Reopen when the missing capability, current grant, fixture, or external authority is actually present.
- Never retry the same Host provisioning failure without a new host-side change or new evidence.
