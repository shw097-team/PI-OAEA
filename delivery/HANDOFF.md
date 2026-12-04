# HANDOFF — PI-OAEA MVP (2026-12-04)

## 1. Where things are

| Item | Absolute path |
|---|---|
| Work root W | `C:\Projects\Agent_Workspace\PI-OAEA_Workspace` |
| Product repo | `C:\Projects\Agent_Workspace\PI-OAEA_Workspace\PI-OAEA` |
| Disposable pilot root | `W\pilot` (empty this round; P01 target lives in the repo for evidence binding) |
| Protected root | `W\protected` |
| Cache/tmp | `W\.local` (includes the junction fixture `.local\p01-reparse-fixture`) |
| Raw evidence | `W\evidence` plus `repo\delivery\evidence` |
| Active MP | `repo\delivery\MP\PI-OAEA_MVP_OAEA-MP_v2026.12.03-r3.md` |

## 2. Current state

- Branch `main`, working tree contains this round's work (see `git log`).
- Baseline 0.2.0, oracle `FROZEN_RATIFIED`, T01-P01-001 record.
- Run `run-2026-12-04-p01`: state `IMPLEMENTED`, claim `IMPLEMENTED`,
  19 evidence receipts, no PI/CONTRACT review registered (both reviews exist as
  receipts but one FAIL makes the PI gate contested).
- Four packages installed under `%USERPROFILE%\.codex\plugins\cache\pi-oaea-local\`
  version `0.1.0`; marketplace `pi-oaea-local` registered in the user config.

## 3. Resume commands

```powershell
$W = 'C:\Projects\Agent_Workspace\PI-OAEA_Workspace'
$R = Join-Path $W 'PI-OAEA'
Set-Location $R
git status --porcelain=v1 --untracked-files=all
git rev-parse HEAD

python -m unittest discover -s tests -v
python tools/validate.py baseline --file tests/fixtures/baseline/p01-file-stats.json --root .
python tools/validate.py handoff --run delivery/runs/run-2026-12-04-p01/run.json --stage pi-to-oaea --root .
python tools/validate.py admission --run delivery/runs/run-2026-12-04-p01/run.json --policy delivery/policy/owner-policy-p01.json --root .
python tools/validate.py result --run delivery/runs/run-2026-12-04-p01/run.json --root .
foreach ($s in 'requirements-and-design','requirements-and-design-review','implementation-planning','implementation-readiness-review') {
  python tools/validate.py package --dir "plugins/$s" --shared shared
}
python tests/run_p01.py --label v1
python tests/build_run_record.py
```

OpenSpec:

```powershell
openspec validate pi-oaea-mvp-skeleton --strict --json --no-interactive
Push-Location pilots/p02; openspec validate add-note-updated-at --strict --json --no-interactive; Pop-Location
```

## 4. Why the gates stop

1. **PI review contested.** `delivery/evidence/t05-p01/reviews/pi-review-0.2.0.md` (delta PASS) and `pi-review-0.2.0-full-fail.md` (full FAIL)
   is a PASS on the eight 0.1.0 findings. `pi-review.md` (Hegel) is a FAIL on
   freeze authority, oracle edits after the freeze, and ACC-007 wording.
   A conflict in the same domain must not be silently resolved by the maker.
2. **No independent receiver.** `admission.receiver_kind = owner-delegation`,
   `independent = false`. MP §0.2 allows this for scoped E2E, but it caps the
   claim and cannot produce `EXECUTION_ADMITTED` as an independent record.
3. **Host PEP is workspace-level.** Deny probes to `C:\Windows\Temp` and the
   user home are real; per-read isolation and a separate receiver are not.
4. **T06/T09 not executable here.** Upstream commits cannot be pinned without
   network, and Chat/Work surfaces were not opened in a fresh session.

## 5. Minimal recovery to raise the claim

- Resolve the PI conflict: either (a) obtain an Owner ratification record that
  binds the oracle hash and supersedes the agent-recorded freeze, then re-run an
  independent PI review on the exact bytes; or (b) revert dispositions to
  `PROPOSED` and re-review.
- Fix ACC-007/REQ-007 wording so flag refusal is a hard acceptance, not
  "supplementary", then re-freeze and re-review.
- Bind the oracle hash inside `T01_FREEZE.json` and re-run `run_p01.py` after
  every oracle edit.
- Provide an actual receiver record or accept a permanent `VERIFIED` cap.
- T06: network access to pin Matt/gstack/Superpowers commits and licences.
- T08: real private account/workspace; T09: fresh Chat/Work/Codex sessions.

## 6. Open findings (carried)

| ID | Summary | Owner |
|---|---|---|
| F-PI-FREEZE | `FROZEN_RATIFIED` is agent-recorded, not an independent signature | Owner |
| F-PI-ORACLE-EDIT | oracle edited after the freeze record without a new freeze | Maker |
| F-PI-ACC007 | ACC-007 says flag refusal is supplementary while the oracle expects exit 2 | Maker |
| F-CR-PEP | no independent receiver / per-read PEP | Host/Owner |
| F-T06-PIN | upstream methods unpinned | Network/Owner |
| F-T09-SURFACE | Chat/Work not exercised | Host |

## 7. Installed plugin rollback

```powershell
codex plugin remove requirements-and-design@pi-oaea-local
codex plugin remove requirements-and-design-review@pi-oaea-local
codex plugin remove implementation-planning@pi-oaea-local
codex plugin remove implementation-readiness-review@pi-oaea-local
codex plugin marketplace remove pi-oaea-local
```

Only the local cache and the marketplace entry are affected; the product repo
and the evidence are untouched.
## 8. New-session start checklist

1. `cd` to the product repo; run `git status`, `git log -3 --oneline`,
   `git ls-remote origin refs/heads/main` and confirm `main` is
   `ba2bd72d5918b532810294d862286c232d4d5a3f` or a later commit.
2. Read `delivery/LAYERS.md` first: it says which artifact is PRIMARY, FROZEN,
   CANDIDATE or DISPOSABLE, so nothing gets promoted by accident.
3. Read `delivery/CLOSEOUT.md` §7 (claim ceiling) and §8 (open blockers).
4. Re-run the four gate commands in §3 above; all must still be green before
   touching the baseline.
5. If you intend to change the oracle, clear the read-only attribute first and
   create a new freeze record; never edit it in place.
6. The reparse fixture lives at `W\.local\p01-reparse-fixture`; recreate with
   `cmd /c mklink /J ...\linkdir ...\real` if missing (needs an unsandboxed
   shell).
7. Disposable paths (`workroot`, `__pycache__`) are safe to delete at any time.
