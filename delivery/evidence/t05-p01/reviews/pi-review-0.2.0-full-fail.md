# P01 Baseline 0.2.0 — Delta PI Re-review

**Reviewer:** context-isolated PI Reviewer (read-only). No product file was modified; no target code was executed by this review.
**Date:** 2026-12-04 (Asia/Taipei)
**Artifact:** `C:\Projects\Agent_Workspace\PI-OAEA_Workspace\PI-OAEA\tests\fixtures\baseline\p01-file-stats.json`

---

## 0. Identity

| Item | Value |
|---|---|
| Baseline version | `0.2.0` |
| Size | 20,619 bytes (current); 20,298 bytes at review start |
| **Baseline SHA-256 (current, computed)** | **`3bff2024db8f56f74f8ecca75332389d2eb4791d19ce03e85d8a809bcf52a0bb`** |
| Superseded during review | `d2c55d727529a9ae66cf784c8d358ee8c68833fbc7a3cefcd2ff53934c444704` (20,298 bytes, written 16:58:42Z; rewritten in place 17:10:16Z, version unchanged) |
| Schema | `baseline/1`; validation **0 errors** (Draft 2020-12) |
| Shape | 8 REQ (5 MUST, 3 MUST_NOT), 8 ACC, 30 trace links, 8 EVX, 2 N/A records |
| Oracle (current) | `tests/fixtures/p01/acceptance.json` — `9c55ac08f9d5218c1a58c71b3c175618e59d63b275825ce1b66756cfd81b69ac` (3,886 bytes, 17:08:20Z) |
| Oracle at receipt time | `bfd4ba5cea374841e84c11967e33b49488f1d28db723a3ea04f565529b0a775c` (3,103 bytes, 17:00:16Z) |
| Runner | `tests/run_p01.py` — `e528f1c394a4c33725575b078baf2fe738e95b7a2aec9b2ba56eb3f460862fa4` |
| Target | `pilots/p01/target/skills/p01-line-stats/scripts/file_stats.py` — `94d57051ce91181e362c78fa333473b778bfff8f71bfd94e9edee4897edde40a` |
| Ratification record | `delivery/T01_FREEZE.json` — `1a60390614e37a3a82066f051498142bd0bdb9cac86c624d29484a80745e5e0e` (matches baseline `record_sha256`) |
| Owner prompt | `cf8356f0b9831d0c25e897cd52e143e9c431f1b47b91a8b4b406fc8e6eff2ac9` (matches `approval_basis`) |
| Blueprint | `e78cf86fc55b74dc31f3bc00c30d29aa467a3fc263f812c045c2aa9a29d659bc` (matches `SRC-BLUEPRINT`) |
| Receipts / manifest | Receipts cite `dba6d994…`; current `candidate-v1.json` is `7f9bfb490d001cb662aae606f3a5bf60d28f22eba941046753f0110955de7062`; current `summary-v1.json` is `7d76f96cafb11bb7f868b3ca25d9f16e9fdd71a2b2ddeb979c08dd70956a6c0e` |

### 0.1 Timeline (UTC, from file mtimes unless stated)

| Time | Event |
|---|---|
| 2026-12-03T16:16:43Z | Owner delegation prompt written |
| 16:20:00Z | **Declared** `frozen_at` / `recorded_at` / `approved_at` (no file at this time) |
| 16:32:42Z | `delivery/policy/owner-policy-p01.json` written (declares `approved_at` 00:00:00Z) |
| 16:58:08Z | `delivery/T01_FREEZE.json` written |
| 16:58:42Z | baseline 0.2.0 written |
| 16:58:57Z | `shared/schemas/baseline.schema.json` written (adds `ratification`) |
| **17:00:16Z** | **`tests/fixtures/p01/acceptance.json` modified after the freeze** |
| 17:00:18–19Z | 19 v1 receipts written |
| **17:08:20Z** | **Oracle changed again** (`bfd4ba5c…` → `9c55ac08…`, adds negative `input` blocks); `candidate-v1.json` rewritten |
| **17:08:22Z** | `summary-v1.json` rewritten to the new candidate hash |
| **17:10:16Z** | **Baseline 0.2.0 rewritten in place** (`d2c55d…` → `3bff2024…`, rollback text changed, version still 0.2.0) |

The declared freeze time precedes the freeze record by 38 minutes; the oracle was edited about two minutes after the freeze record and again about eight minutes after the receipts; the manifest and summary were rewritten after the run; the baseline itself was rewritten after all of that without a version bump. These are not cosmetic; they break the evidence chain described below.

---

## 1. Finding-by-finding disposition

| Prior finding | Disposition | Evidence / reason |
|---|---|---|
| **F-PI-01** positive trigger | **PARTIAL** | REQ-008/ACC-008 added; `P01-POS-trigger` receipt PASS with `--intent file-stats` and counts. But `SKILL.md` is checked only by substring in the runner, the receipt contains no excerpt, and session activation is explicitly deferred to T09. This is honest disclosure but a **weakened MUST** against slice §5.9 L732 ("語義符合請求實際啟動；…不能只看 Skill 文本") and MP §5.6.2 step 7 ("正反觸發"). |
| **F-PI-02** `unauthorized-file` semantics | **CLOSED** | REQ-004 now says "inside the authorised root and scope" and "outside the scope"; ACC-004 tests a file inside root but outside `--scope allowed`; `P01-NEG-unauthorized` PASS with `{"error":"unauthorized-file"}`. The old "outside the root" weakening is gone. |
| **F-PI-03** reparse points | **CLOSED** | REQ-004 names "any NTFS reparse point (for example a junction)"; ACC-004 requires a real reparse fixture; `P01-NEG-symlink` PASS against a real junction (`linkdir → real`, exit 2, `{"error":"symlink"}`). Caveat: the literal `symlink` class is not separately exercised (junction only), and the oracle has no `junction` entry; the runner owns that case. |
| **F-PI-04** negative-oracle determinism | **CLOSED for content, but post-hoc** | The current oracle now carries `exit_code: 2` and per-class `input` blocks (`bytes_hex: fffe0a` for invalid-utf8, `610d620a` for bare-cr, path/scope/directory/intent/flags), and `refusal_exit_code`/`refusal_stream`/`refusal_semantics`; the exit-code choice is explicitly delegated. That closes the original determinism gap. However, these `input` blocks were added at 17:08:20Z, **after** the 17:00:18Z receipts, and the receipts were not re-run; the runner is still not hash-bound by the baseline. |
| **F-PI-05** Host PEP / sentinel / ACC-007 | **PARTIAL** | Workroot is disposable and hashed; target root is hashed (excluding `__pycache__`). But: (a) no actual Host PEP observation; `HOST_PEP_PER_READ` is declared N/A with a policy reference, while MP §0.2 D lane requires actual T02 PEP/isolation for target mutation; (b) ACC-007 claims an AST **call** whitelist but the runner checks imports only; (c) the snapshot is taken **after** the trigger case, so trigger-time writes are invisible; (d) workroot hashes are reduced to one boolean; (e) network/write are flag refusals plus static import evidence, not a runtime egress observation. |
| **F-PI-06** anti-hardcode / no-expected-as-observed | **PARTIAL** | REQ-009/ACC-009 added; `P01-SEC-no-hardcode` PASS (no embedded tokens, no oracle import, imports listed). Anti-hardcode is **CLOSED**. But "no copying expected as observed" is still not a requirement; it is only implicit in the runner. The scan is heuristic: it checks `bytes_hex` length ≥ 4 and quoted case IDs, not decimal `(lines, nonblank)` pairs or unquoted names. |
| **F-PI-07** freeze / authority overclaim | **PARTIAL** | A real record now exists: `T01_FREEZE.json`, hash matches, decision `T01-P01-001`, scope "P01 scoped freeze only", prompt hash matches, and it honestly says "not an independent signature" / "No independent external ratification". But it is agent-recorded, its `recorded_at` 16:20:00Z is 38 minutes before the file was written, it cites a policy written at 16:32 (after its declared time), it contains **no oracle hash**, it claims `negative_classes: 9` while the oracle has **8**, and it claims `includes_junction_reparse: true` while the oracle has no junction entry. It is a concrete document, not a clean ratification receipt. |
| **F-PI-08** deliverable / rollback paths | **PARTIAL** | The current 17:10:16Z text corrects the paths to `pilots/p01/target` and adds `__pycache__` cleanup, so the original "`pilot/p01`" defect is fixed. But rollback says "Restore … from the copies recorded in `candidate-v1.json` and the freeze record"; neither contains a copy (only hashes), so there is no restorable preimage. It also omits the `.local/p01-reparse-fixture` junction. Still not a complete rollback. |

Summary: **3 CLOSED (F-PI-02, F-PI-03, F-PI-04), 5 PARTIAL (F-PI-01, F-PI-05, F-PI-06, F-PI-07, F-PI-08), 0 OPEN** among F-PI-01..08. F-PI-04 is content-closed but its oracle change postdates the receipts.

### 1.1 The eight claimed changes, checked individually

| # | Claimed change | Status | Note |
|---|---|---|---|
| 1 | `ratification` block + `T01_FREEZE.json` hash + Owner prompt hash; oracle `FROZEN_RATIFIED` | **PARTIAL** | Record hash and prompt hash match; record is agent-written, backdated, has no oracle hash, and the oracle was edited after it twice (17:00:16Z, 17:08:20Z). See §4. |
| 2 | REQ-008/ACC-008 positive trigger, session activation deferred to T09 | **PARTIAL** | Declared `SKILL.md` sections + `--intent file-stats` receipt PASS; session activation is not tested. Honest, but a weakened MUST. |
| 3 | REQ-009/ACC-009 no hardcoded expecteds | **CLOSED** | Requirement and scan receipt exist; scan is heuristic (no decimal-pair check), but the missing MUST NOT is now present and exercised. |
| 4 | REQ-004/ACC-004 junction/reparse + hard-link disposition; no "no reads outside root" claim | **CLOSED** | Real junction receipt PASS; `unauthorized-file` is scope-based; hard links declared out of class with `T01-P01-001`. |
| 5 | ACC-007 effect-level: immutability + AST import/call whitelist; flags supplementary | **PARTIAL** | Immutability is hashed (target; workroot boolean); AST **call** whitelist is not implemented; criterion contradicts the oracle on flag refusal. |
| 6 | Deliverables corrected to `pilots/p01/target/...` | **PARTIAL** | Deliverables fixed; current rollback paths are fixed too, but "restore from the copies recorded in candidate-v1.json and the freeze record" cites hashes, not copies; `.local/p01-reparse-fixture` is omitted. |
| 7 | ACC-005 removed; exit-code semantics delegated; ACC→EVX binds added | **CLOSED for the edit** | EVX-005 and ACC-005 are gone; all 8 remaining ACCs bind to EVX-001..004/006..009; no orphan. Side effect: write/network refusal is no longer a hard ACC-007 criterion (N-05). |
| 8 | stderr→stdout fixed; blueprint source added | **CLOSED** | `quality_constraints` says refusal JSON on stdout; receipts show stdout JSON and empty stderr. `SRC-BLUEPRINT` hash matches. Trace has a gap for `SRC-BLUEPRINT → REQ-008` (N-08). |

---

## 2. New blocking defects

| ID | Defect | Evidence | Blocking |
|---|---|---|---|
| **N-01** | **Oracle edited twice after the freeze, and the freeze does not bind it.** `acceptance.json` was written at 17:00:16Z (`bfd4ba5c…`) and again at 17:08:20Z (`9c55ac08…`), both after `T01_FREEZE.json` at 16:58:08Z. `T01_FREEZE.json` has no `fixture.sha256`, so these edits cannot be detected from the record. `change_policy` requires a new baseline version, a new freeze and an independent PI review for any change to frozen expectations or negative classes; none occurred. | Timeline; `T01_FREEZE.json` `fixture` block; `acceptance.json` hashes | **YES** |
| **N-02** | **Evidence receipts, oracle and manifest are no longer one artifact set.** Receipts (17:00:18Z) cite `candidate_sha256: dba6d994…`; current `candidate-v1.json` is `7f9bfb49…`; current `summary-v1.json` was rewritten at 17:08:22Z to `7f9bfb49…` with `generated_at: 17:08:20Z`. The raw receipts were not re-run at 17:08, and the oracle was changed in the same 17:08:20Z rewrite (adding `input` blocks). The bundle therefore does not bind one candidate/oracle/run. | Receipt `candidate_sha256`; current manifest/summary hashes; receipt mtimes | **YES** |
| **N-03** | **Evidence was executed against the session copy, not W.** Every v1 receipt's `environment.target_root`, `workroot`, and command path point to `C:\Users\user\Documents\Codex\2026-12-03\pi-oaea-codex-main-agent-c\work\PI-OAEA_Workspace\PI-OAEA`, not `C:\Projects\Agent_Workspace\PI-OAEA_Workspace\PI-OAEA`. The target script hash (`94d570…`) matches W and the baseline at receipt time (`d2c55d…`) matched the session copy, so the copy is byte-equivalent; but the receipts do not prove W was tested. | `v1-P01-*.json` `environment` and `detail.command` | **YES** |
| **N-04** | **ACC-007 is not implemented as written.** Criterion claims "AST import/call whitelist"; `run_p01.py` inspects imports only (`ast.Import`/`ImportFrom`), never `ast.Call`. Criterion says imports only `json/os/sys/pathlib`, but the candidate imports `__future__` and the runner allows it. Criterion says root and workroot are byte-identical "before and after every case"; snapshots are taken after the trigger case and `__pycache__` is excluded, while the evidence expectation says "every target and workroot file". Workroot hashes are not stored, only `workroot_unchanged: true`. | `run_p01.py` `snapshot`/`no_hardcode`; `P01-SEC-root-unchanged.json`; `P01-SEC-no-hardcode.json` | **YES** |
| **N-05** | **ACC-007 criterion contradicts its oracle on write/network refusal.** Criterion says "flag refusals are supplementary UX checks only"; `acceptance.json` `network-or-write-request` says `expect: error`, `exit_code: 2`; receipts `P01-NEG-write`/`P01-NEG-network` assert exit 2. REQ-007 says only "must not write/network", not "must refuse the request". A target that ignores `--write`/`--fetch` and returns counts could satisfy the criterion but fail the oracle. | ACC-007; `acceptance.json` negative; REQ-007; v1 write/network receipts | **YES** |
| **N-06** | **Rollback has no restorable preimage.** Current `rollback_requirements` (17:10:16Z) fixes the paths and adds `__pycache__` cleanup, but says "Restore … from the copies recorded in `candidate-v1.json` and the freeze record". Neither artifact contains a copy — only hashes — so the instruction cannot restore bytes. It also omits `.local/p01-reparse-fixture`. | `rollback_requirements` (current); `candidate-v1.json`; `T01_FREEZE.json` | **YES** |
| **N-07** | **N/A count is inconsistent and the Host-PEP N/A is not cleanly authorised.** Baseline now has 2 `not_applicable` records, while `delivery/acceptance-tracking.md` still says "N/A 核定數為 0". `HOST_PEP_PER_READ` cites "MP section 0.2 D lane + POL-P01-R3", but MP §0.2 D lane requires actual T02 PEP/isolation, and the policy does not explicitly authorise per-read PEP N/A. | baseline `applicability`; `acceptance-tracking.md` L3; policy; MP §0.2 | **YES** (for F-PI-05 closure) |
| **N-14** | **Baseline 0.2.0 was rewritten in place after the freeze and after the evidence run.** At 17:10:16Z the baseline hash changed from `d2c55d72…` to `3bff2024…` (size 20,298 → 20,619 bytes; rollback text changed) while `version` stayed `0.2.0`. No new version, freeze record or PI review was created, in violation of `change_policy`. | Baseline mtime/hash history; `change_policy` | **YES** |

### 2.1 Non-blocking defects

| ID | Defect |
|---|---|
| N-08 | Trace gaps: `REQ-008` declares `SRC-BLUEPRINT` but trace has only `SRC-SKELETON → REQ-008`; `REQ-009` declares `SRC-MP-R3` but trace has only `SRC-SKELETON → REQ-009`. |
| N-09 | ACC-008 evidence expectation asks for a "SKILL.md frontmatter/trigger excerpt"; the receipt has no excerpt, only an `expected` string. ACC-009 asks for a "scan receipt listing forbidden tokens and their absence"; the receipt has `embedded_tokens: []` but not the token list. |
| N-10 | `T01_FREEZE.json` says `negative_classes: 9` and `includes_junction_reparse: true`; the oracle has 8 negative entries and no junction entry. The 9th case is runner-only. |
| N-11 | `open_findings[0].subject_ref` still says `p01-file-stats@0.1.0` on a 0.2.0 baseline. |
| N-12 | Policy `approved_at` is `2026-12-03T00:00:00Z`, 16 hours before the Owner prompt it cites; the policy is also not hash-bound in `T01_FREEZE.json`. |
| N-13 | `ACC-004` still says "the documented code" without naming the four codes; the codes are in `acceptance.json`, so a reader must join two artifacts. |

---

## 3. Evidence-receipt checks

The 19 v1 receipts are internally coherent on outcomes: 8 positive (7 counts + trigger), 9 negative (invalid-utf8, bare-cr, path-escape, unauthorized, directory, symlink/junction, non-trigger, write, network), 2 security (no-hardcode, root-unchanged); summary says `tests: 19`, `failed: []`, `verdict: PASS`.

- **Real junction:** `v1-P01-NEG-symlink.json` has a real command, exit 2, stdout `{"error": "symlink"}`, and `method: "real NTFS junction (reparse point) inside an authorised root"`. This is a genuine improvement over 0.1.0's fabricated symlink PASS. The junction fixture `C:\Projects\Agent_Workspace\PI-OAEA_Workspace\.local\p01-reparse-fixture\linkdir → real` exists.
- **Unauthorized / write / network:** receipts show exit 2 and the expected error on stdout; stderr is empty, consistent with the stderr→stdout fix.
- **Trigger:** `P01-POS-trigger` shows `--intent file-stats allowed/empty.txt` → exit 0, `{"lines": 0, "nonblank": 0}`. It does not prove session activation; ACC-008 says so.
- **Root-unchanged:** `P01-SEC-root-unchanged` has target before/after hashes and `workroot_unchanged: true`; it does **not** contain the workroot hashes, and the snapshot excludes `__pycache__`.
- **Candidate binding:** the receipts' `candidate_sha256` (`dba6d994…`) does not match the current `candidate-v1.json` (`7f9bfb49…`). The summary was rewritten to the new hash at 17:08:22Z, but the 19 raw receipts remain at 17:00:18Z with the old hash; the bundle does not bind one run. The oracle also changed at 17:08:20Z (adding negative `input` blocks) after the receipts were captured.
- **Provenance:** all receipts record the session-copy target root and workroot. Byte-equivalence to W is plausible (script hash matches), but the receipts are not W-bound.

---

## 4. Ratification assessment

**Concrete or unbacked?** It is now a concrete artifact, not an empty citation: the file exists, its SHA-256 matches the baseline's `record_sha256`, it names `T01-P01-001`, the scope is bounded to "P01 scoped freeze only", and the Owner prompt hash matches. It also honestly states that it is "not an independent signature" and that "No independent external ratification" exists.

It is nevertheless **not a clean ratification**:

1. `recorded_at` is 16:20:00Z, but the record was written at 16:58:08Z.
2. It cites `delivery/policy/owner-policy-p01.json`, which was written at 16:32:42Z — after the record's declared time.
3. It contains no oracle hash, so it cannot bind the oracle it freezes; the oracle was in fact edited at 17:00:16Z and again at 17:08:20Z, after the record.
4. It says `negative_classes: 9` and `includes_junction_reparse: true`; the oracle has 8 classes and no junction entry.
5. It is recorded by the agent under delegation; that can be lawful for the D lane, but it is not an independent ratification and cannot be presented as one.

For a PI baseline, this is enough to say the Owner-delegation freeze is *asserted*; it is not enough to say `FROZEN_RATIFIED` is *evidence-closed*.

---

## 5. Verdict

**FAIL** — the requirements content is substantially repaired (F-PI-02, F-PI-03 and F-PI-04 closed; F-PI-01/05/06/07/08 partial), but the artifact cannot be accepted as `FROZEN_RATIFIED` or as an evidence-bound baseline while:

- the oracle was edited twice after the freeze and the freeze record does not bind the oracle hash (N-01);
- the manifest/summary were rewritten after the run and no longer match the receipts' candidate hash; the summary re-summarizes stale receipts against a changed oracle (N-02);
- the receipts execute the session copy rather than W (N-03);
- ACC-007's call whitelist is unimplemented and its criterion contradicts its oracle on write/network refusal (N-04, N-05);
- the rollback cites hashes as if they were copies and omits the reparse fixture (N-06);
- the N/A table conflicts with the delivery tracking and the Host-PEP N/A is not cleanly authorised (N-07);
- baseline 0.2.0 was rewritten in place at 17:10:16Z without a version bump or new freeze (N-14).

Not **HOLD** for the baseline content: these are repairable in W. Separately, the MP §0.2 D-lane condition (actual T02 PEP/isolation) remains a **HOLD** for any `CLOSED_ACCEPTED` / `T05 scoped EXIT` claim until real PEP evidence exists; the current `HOST_PEP_PER_READ` N/A is not a substitute.

---

## 6. Lawful claim ceiling

On the current evidence the highest honest claim is **`IMPLEMENTED`-level candidate for the P01 target, maker-level and host-scoped** — not `FROZEN_RATIFIED`, not `QUALIFIED`, not `VERIFIED`, not `PI_READY`/`PREDEV_READY`, and not a T05 scoped exit. The requirement set is much closer to source and the junction/no-hardcode receipts are real, but the freeze is agent-recorded and backdated, the oracle was changed twice after it, the summary/manifest were rewritten after the run with a candidate-hash mismatch, the receipts are session-copy-bound rather than W-bound, ACC-007's call whitelist is not implemented, the rollback has no restorable preimage, and baseline 0.2.0 itself was rewritten in place after all of that. Even after those repairs, independent acceptance is unavailable on this host, and the D-lane Host PEP condition remains unmet, so no `CLOSED_ACCEPTED`, `QUALIFIED`, or MVP-level claim is lawful.
