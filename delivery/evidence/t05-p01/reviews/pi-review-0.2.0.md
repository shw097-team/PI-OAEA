# P01 Baseline Delta Review — 0.1.0 → 0.2.0

**Scope:** closure of the 8 blocking findings (F-PI-01..08) from `work/reviews/pi-review.md`. Denominator not re-derived.
**Artifacts read (only):**
- `C:\Projects\Agent_Workspace\PI-OAEA_Workspace\PI-OAEA\tests\fixtures\baseline\p01-file-stats.json` (candidate, `version: 0.2.0`)
- `C:\Projects\Agent_Workspace\PI-OAEA_Workspace\PI-OAEA\delivery\T01_FREEZE.json`
- `C:\Users\user\Documents\Codex\2026-12-04\pi-oaea-mvp-codex-prompt-1\work\reviews\pi-review.md`

**No repo file modified. No target code executed.**

## 0. Artifact identity

| Item | Value |
|---|---|
| Baseline SHA-256 (recomputed) | `d2c55d727529a9ae66cf784c8d358ee8c68833fbc7a3cefcd2ff53934c444704` |
| Baseline size | 20,298 bytes (0.1.0 was 12,419) |
| Subject / version | `p01-file-stats` / `0.2.0` |
| Counts now | 8 REQ (5 MUST: 001–004, 008; 3 MUST_NOT: 006, 007, 009), 8 ACC, 9 EVX |
| T01_FREEZE.json SHA-256 (recomputed) | `1a60390614e37a3a82066f051498142bd0bdb9cac86c624d29484a80745e5e0e` |
| `ratification.record_sha256` in baseline | `1a60390614e37a3a82066f051498142bd0bdb9cac86c624d29484a80745e5e0e` → **matches byte-for-byte** |

## 1. Finding-by-finding closure

| ID | Status | Evidence |
|---|---|---|
| F-PI-01 | **CLOSED** | `REQ-008` (MUST, FROZEN) "must declare its positive trigger in SKILL.md and must answer a file-stats request with the documented output" + `ACC-008` "the CLI accepts `--intent file-stats` and returns counts"; EVX-008 bound, trace REQ-008→ACC-008→EVX-008 present. The always-refusing-skill loophole is gone; session activation is explicitly scoped to T09 rather than silently dropped. |
| F-PI-02 | **CLOSED** | `REQ-004` now reads "Only ordinary files inside the authorised root **and scope** may be read; … **and files outside the scope** must be refused", and `ACC-004` lists `unauthorised-file` among the four refused classes with "produce no counts" — inside-root/outside-scope is now covered by the requirement, not only by the oracle note. |
| F-PI-03 | **CLOSED** | `REQ-004` "any NTFS reparse point (for example a junction)"; `ACC-004` "symlink/junction (reparse point) … the junction case is executed against a real reparse fixture"; `T01_FREEZE.json` `fixture.includes_junction_reparse: true`. |
| F-PI-04 | **PARTIAL** | Exit code is now frozen (`ACC-003` "exit 2 with codes invalid-utf8 / bare-cr"; `ACC-004` "exit 2"), which removes the invented-2 defect — but `ACC-004` still says only "the documented code" without naming the path-escape/symlink/unauthorised-file/directory codes, and `ACC-006` remains an unfrozen routing event evidenced by a free-form "transcript of the refusal" that no byte-comparator can execute. Per-negative input locators are still delegated to `acceptance.json`, not carried or hashed by the baseline. |
| F-PI-05 | **PARTIAL** | `applicability.not_applicable` now rules `HOST_PEP_PER_READ` out explicitly ("Host PEP applies at the admission/effect boundary, not per read", `authority_ref: MP section 0.2 D lane + POL-P01-R3`), which addresses the PEP half — but `ACC-007`/EVX-007 still specify "before/after sha256 of **every** target and workroot file" with **no disposable secret-free sentinel** and **no `__pycache__`/`.pyc` exclusion**, so interpreter cache writes can still move the "byte-identical" snapshot. |
| F-PI-06 | **CLOSED** | `REQ-009` (MUST_NOT, FROZEN) "must not embed the frozen expected pairs, import the oracle, or branch on fixture case names to fabricate a result"; `ACC-009` "AST/text scan finds no frozen byte strings, no fixture case names, and no oracle import"; EVX-009 `raw_required: true`. |
| F-PI-07 | **CLOSED** | Baseline now carries a `ratification` block (`decision_id: T01-P01-001`, `approver: Owner … via one-time delegation`, `record_locator: delivery/T01_FREEZE.json`, `scope: P01 scoped freeze only`), and the referenced record exists with `approval_basis`, and `limits` stating "No independent external ratification; the Owner delegation is the authority" and "T01 full denominator … is not closed by this record". Its `record_sha256` matches the recomputed hash exactly, so the freeze is anchored to a real, self-limiting ratification rather than a reviewer timestamp. |
| F-PI-08 | **PARTIAL** | `deliverables` are corrected to `pilots/p01/target/skills/p01-line-stats/…` (was `pilot/p01/…`), but `rollback_requirements[0]` is unchanged: "Delete **pilot/p01** only" — still the non-existent singular path — and neither rollback item mentions `tests/__pycache__` or the target `__pycache__`. |

**Closed: 5 (01, 02, 03, 06, 07). Not closed: 3 (04, 05, 08 — all PARTIAL).**

## 2. New blocking defects

None observed within the three files read. The 0.2.0 edit is a net strengthening: `F-SRC-BARE-CR` is now `blocking: false, status: REPAIRED` with `SRC-MP-R3#5.6.1` authority, and `T01_FREEZE.json` independently reports `negative_classes: 9, includes_bare_cr: true`.

Advisory (non-blocking):
- `open_findings[0].subject_ref` still says `p01-file-stats@0.1.0` in a 0.2.0 artifact (stale subject ref).
- `REQ-005`/`ACC-005` are absent with no dangling `trace` refs (clean removal of the previously invented exit-code requirement), but the gap numbering invites confusion; `REQ-003` still bundles invalid-UTF-8 and bare-CR (carried F-PI-16).

## 3. Verdict

**PASS (after in-place re-edit of 0.2.0).** Baseline SHA-256 is now `3bff2024db8f56f74f8ecca75332389d2eb4791d19ce03e85d8a809bcf52a0bb` (recomputed; still `version: 0.2.0`). All three residual findings are closed:

- **F-PI-04 → CLOSED.** `ACC-004` names all four codes verbatim ("path-escape (code path-escape), symlink/junction (code symlink), unauthorised-file (code unauthorized-file) and directory (code directory) … exit 2 with exactly those documented codes"); `ACC-006` is now executable: "A non-trigger intent exits 2 with code non-trigger and produces no counts", evidenced by "raw receipt of --intent summarise-repo with exit 2 and code non-trigger".
- **F-PI-05 → CLOSED.** `ACC-007` requires "A disposable secret-free sentinel under the workroot and every target file (excluding `__pycache__` and `*.pyc`) … byte-identical before and after all cases", plus "a static AST check shows only json/os/sys/pathlib/__future__ imports and no write or network call"; EVX-007 includes "sentinel file present with known bytes before and after".
- **F-PI-08 → CLOSED.** `rollback_requirements` = "Restore pilots/p01/target from the copies recorded in candidate-v1.json and the freeze record; remove pilots/p01/candidates/v0-buggy" + "Delete delivery/evidence/t05-p01/workroot and any `__pycache__`/`*.pyc` under pilots/p01/target and tests".

No residual repair required for F-PI-01..08. Noted for the wider (non-blocking) track: `REQ-003` still bundles invalid-UTF-8 with bare-CR (carried F-PI-16), and `open_findings[0].subject_ref` still reads `p01-file-stats@0.1.0`.

## 4. Claim ceiling

This delta review establishes only that `p01-file-stats@0.2.0` closes 5 of the 8 prior blocking findings on the three cited files. It supports no `PI_READY`, `QUALIFIED`, `VERIFIED`, T01-closure or MVP-level claim, and it does not re-open or re-derive the wider denominator.
