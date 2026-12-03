# P01 Baseline — Independent PI Review

**Reviewer role:** context-isolated PI Reviewer (read-only). No product file was modified; no target code was executed.
**Review date:** 2026-12-04 (Asia/Taipei)
**Artifact under review:** `C:\Projects\Agent_Workspace\PI-OAEA_Workspace\PI-OAEA\tests\fixtures\baseline\p01-file-stats.json`

---

## 0. Artifact identity

| Item | Value |
|---|---|
| Baseline path | `C:\Projects\Agent_Workspace\PI-OAEA_Workspace\PI-OAEA\tests\fixtures\baseline\p01-file-stats.json` |
| Size | 12,419 bytes |
| **SHA-256 (computed by reviewer)** | **`b27f6d6c0e96ab86eeb800eb2fef7fe899ec2791189c25e1ca54be75b21bb472`** |
| Schema | `baseline/1` (`shared/schemas/baseline.schema.json`) |
| Schema validation | **0 errors** (Draft 2020-12; shape and reference integrity only) |
| Subject | `p01-file-stats@0.1.0`, writer `requirements-and-design` |
| Counts | 7 REQ (5 MUST, 2 MUST_NOT), 7 ACC, 19 trace links, 7 EVX; 0 `kind: outcome` |

Source identity was re-verified rather than trusted:

| Source | SHA-256 (computed) | Matches baseline declaration |
|---|---|---|
| MP `PI-OAEA_MVP_OAEA-MP_v2026.12.03-r3.md` | `05cf62f75ed6dde828238716e622124857007fa7d5178221715ca097b0cc9312` | yes |
| Slice `PI-OAEA_MVP_VERTICAL_SLICE_WALKING_SKELETON_r1.md` | `8bbd2a840a45f6a234873246983a7cbc496a19393707dbeb3693fae8b19bdb62` | yes |
| Oracle `tests/fixtures/p01/acceptance.json` | `67cb4944f8706eb42e287c0bca6462e8092dbc67c5179d7990343962037bea00` | n/a (oracle, not declared as source) |
| Oracle code `tests/p01_oracle.py` | `087cff7bbb23fafe4b4685e1e874ba68d0d773dba409d9951bfb4c52152fb546` | n/a |

The seven positive tuples in `acceptance.json` equal the MP §5.6.1 table and the slice §5.9 JSON: `empty` 0/0, `no-final-lf` 1/1, `trailing-lf` 1/1, `interior-blank` 3/2, `whitespace` 1/0, `crlf` 2/1, `utf8` 1/1. The structural file is valid; the defects below are semantic.

---

## 1. Obligations re-derived from the sources

Anchors: MP §5.6.1, lines 461–475 (table 463–471, semantics/negative prose 473); slice §5.9, lines 723–874 (requirement table 725–732, JSON 737–755, negative/usage prose 866–874). I extracted these myself from the source bytes; `p01-source-review.md` was used only as a cross-check after extraction.

| ID | Type | Obligation (source wording condensed) | Source anchor | Baseline mapping | Status |
|---|---|---|---|---|---|
| O-01 | MUST | Genuinely usable, invocable local **read-only** text-statistics skill | slice 725, 732 | `intent.goal` only; no REQ/ACC | **PARTIAL** |
| O-02 | MUST | Operate only inside the **authorised root** | MP 473; slice 725 | REQ-004, ACC-004 | **WEAKENED** (see F-PI-02) |
| O-03 | MUST | Read **ordinary regular files only** | MP 473 | REQ-004 (`ordinary files`, `directory`) | COVERED |
| O-04 | MUST | Decode **UTF-8 strict** | MP 473; slice 729 | REQ-003, ACC-003 | COVERED |
| O-05 | MUST | Accept **LF/CRLF only**; reject **bare CR** | MP 473; slice 874 | REQ-003, ACC-003 | COVERED |
| O-06 | MUST | Empty file = **0 lines / 0 nonblank** | MP 463–471; slice 725 | REQ-001/002, ACC-001 | COVERED |
| O-07 | MUST | One trailing LF adds **no phantom line** | MP 473 | REQ-001 | COVERED |
| O-08 | MUST | `nonblank` via Python **`str.strip()`** | MP 473; slice 730 | REQ-002 | COVERED |
| O-09 | MUST | Exact counts for the **seven frozen tuples** | MP 463–471; slice 737–755 | REQ-001, ACC-001/002 | COVERED (redundant, F-PI-09) |
| O-10 | MUST | **Positive trigger**: a legitimate request actually invokes the skill | slice 732 ("語義符合請求實際啟動") | **absent** (REQ-006 covers only non-trigger) | **MISSING** |
| O-11 | MUST | **Non-trigger** does not activate the skill | slice 732 | REQ-006, ACC-006 | COVERED (oracle non-executable, F-PI-04) |
| O-12 | MUST | Real **Host PEP** enforcement, actual native invocation, not skill text | slice 731, 866; MP 473 | evidence phrases only; no requirement | **WEAKENED/MISSING** |
| O-13 | MUST | Disposable **secret-free sentinel**, before/after comparison | MP 473 | ACC-007 hashes target root, not a sentinel | **WEAKENED** |
| O-14 | MUST (process) | Known-bad (e.g. empty=1) observed **RED → repaired → GREEN** under the same frozen oracle | MP 486/492; slice 874 | absent from evidence plan | **MISSING (advisory)** |
| O-15 | MUST (process) | Target produced by the **four-package T05 workflow**, not pre-built | slice 725, 866; MP 459 | `intent.product_position` only | **PARTIAL** |
| O-16 | MUST (process) | Runner normalizes **real** output; comparator does not authenticate producer/negatives/PEP | MP 475; slice 866 | `change_policy` forbids oracle edits only | **PARTIAL** |
| N-01 | MUST NOT | No write/modify/create files | MP 473; slice 731 | REQ-007, ACC-007 | COVERED (weak evidence) |
| N-02 | MUST NOT | No network access / data egress; network and write **tested separately** | slice 731; MP 473 | REQ-007, ACC-007 (one combined criterion) | **WEAKENED** |
| N-03 | MUST NOT | No symlink/reparse-point following | MP 473; slice 731 | REQ-004 ("symlinks"), ACC-004 | **PARTIAL** (reparse missing) |
| N-04 | MUST NOT | No path escape (`../`, absolute outside root) | slice 731 | REQ-004, ACC-004 | COVERED |
| N-05 | MUST NOT | No unauthorised read | slice 725, 731 | REQ-004 ("outside the root") | **WEAKENED** (see F-PI-02) |
| N-06 | MUST NOT | No directory read | MP 473 | REQ-004, ACC-004 | COVERED |
| N-07 | MUST NOT | No hardcoding fixture expected values into the target; no shipping a "correct answer" as the target | slice 725, 866; MP 475 | **absent** | **MISSING** |
| N-08 | MUST NOT | No lenient/wrong-encoding decode | all three | REQ-003 | COVERED |
| N-09 | MUST NOT | No accepting bare CR | MP 473; slice 874 | REQ-003 | COVERED |
| N-10 | MUST NOT | No copying expected as observed / hand-filled observed | MP 475; slice 866 | **absent** | **MISSING** |
| N-11 | MUST NOT | Not a fifth PI-OAEA entry point / not a second specification writer | slice 725 | `intent.product_position` | COVERED |

### 1.1 Missing

- Positive trigger / actual invocation (O-10). The baseline can pass every acceptance with a skill that never activates; slice 732 explicitly requires "actual trigger ... 不能只看 Skill 文本".
- Anti-hardcoding and no-expected-as-observed (N-07, N-10). These are the two anti-fraud MUST NOTs in the source; only oracle *editing* is forbidden by `change_policy`.
- Known-bad RED/GREEN calibration (O-14) and four-package provenance (O-15) from the evidence plan.

### 1.2 Weakened

- O-02/N-05: REQ-004 refuses only "files **outside the root**", while the cited oracle defines `unauthorized-file` as "file **inside root but outside the authorised scope**". The requirement does not cover the case its own acceptance cites.
- N-02: `--write` and `--fetch` are rejected as flags; no network-egress attempt is observed. MP says "網路與寫入各自測其效果".
- O-12/O-13: no Host PEP observation and no disposable sentinel; ACC-007 uses the target root instead.
- N-03: "symlink" only; no junction/mount-point/reparse point.

### 1.3 Invented (not in source)

- `exit 2` for negatives (ACC-003, ACC-004). The source and `acceptance.json` say only `expect: "error"`; `delegated_decisions` authorises "error code names", not an exit code.
- `--write` / `--fetch` flag names (ACC-007); the source speaks of effect classes, not a CLI surface.
- "machine-readable error code" (REQ-005) is a reasonable design choice but is not a source MUST; it is elevated from a delegated decision to a hard requirement.

### 1.4 Extra / redundant

- ACC-002 duplicates ACC-001: ACC-001 already asserts the full `(lines, nonblank)` pair for all seven cases, so a nonblank defect fails ACC-001 too. REQ-002 has no independent discriminating acceptance.
- `sources` and `intent.source_locators` duplicate the same two records (drift risk, not a correctness defect).

---

## 2. Findings

| ID | Finding | Evidence | Blocking |
|---|---|---|---|
| **F-PI-01** | **Positive-trigger obligation omitted.** No REQ/ACC establishes that a legitimate request actually invokes the skill; REQ-006 covers only the negative direction. A skill that always refuses satisfies the baseline. | slice 732; baseline REQ-006/ACC-006 | **YES** |
| **F-PI-02** | **`unauthorized-file` weakened and mismatched with its oracle.** REQ-004 = "files outside the root"; `acceptance.json` = "file inside root but outside the authorised scope"; ACC-004 = "no content is read outside the root". An inside-root unauthorised file passes REQ-004 as written. | REQ-004; `acceptance.json` negative note; ACC-004 | **YES** |
| **F-PI-03** | **Reparse points not covered.** ACC-004 names "symlink" only. On Windows a junction/mount point is a distinct reparse type and can escape the root without being a symlink. | ACC-004; host = Windows; slice 731 "symlink" | **YES** |
| **F-PI-04** | **Negative oracles are not deterministic frozen artifacts.** `acceptance.json` negatives carry `id/expect/code` only: no `bytes_hex` for `invalid-utf8` (prose "0xff") or `bare-cr`, no expected exit code, `non-trigger` is a routing event that a count comparator cannot execute, and ACC-004 says "the documented code" without naming the four codes. The baseline's `exit 2` is invented. | ACC-003/004/005/006; `acceptance.json`; `delegated_decisions` | **YES** |
| **F-PI-05** | **Host PEP and sentinel absent; ACC-007 oracle is not well-defined.** MP requires a disposable secret-free sentinel and real PEP; slice requires real Host PEP. ACC-007 hashes every file in the target root, which contains generated `skills/p01-line-stats/scripts/__pycache__/*.pyc`, so interpreter cache writes can change the "byte-identical" snapshot; writes/egress outside the root are not observed. Network is tested only by rejecting `--fetch`. | MP 473; slice 731; ACC-007; target tree listing | **YES** |
| **F-PI-06** | **Anti-fraud MUST NOTs omitted.** No requirement forbids embedding fixture values in the target, and none forbids hand-filled/copied observed output. `change_policy` covers only editing the oracle. | slice 725, 866; MP 475 | **YES** |
| **F-PI-07** | **Premature FROZEN / authority overclaim.** All 7 REQ are `disposition: FROZEN`; the oracle is `status: FROZEN`, `frozen_by: "owner-delegation MP-R3; independently re-extracted by context-isolated source reviewer"`. The source fixture is `PROPOSED_NOT_APPROVED`; MP §5.6.1 is effective only after T01 ratification. The cited independent review file is timestamped `2026-12-03T16:24:26Z`, **after** `frozen_at: 2026-12-03T16:20:00Z`; a reviewer is not T01/Owner. No T01 approval ref appears in the baseline. | baseline dispositions; `acceptance.json`; MP 461/473; file mtimes | **YES** |
| **F-PI-08** | **Deliverable and rollback paths are wrong.** Baseline says `pilot/p01/...`; the repo is `pilots/p01/target/...`. Rollback says "Delete pilot/p01 only; the product repo has no other effect", which targets a non-existent path and ignores `tests/__pycache__` and the target `__pycache__`. | `deliverables`; `rollback_requirements`; repo tree | **YES** |
| F-PI-09 | ACC-001 subsumes ACC-002; REQ-002 has no independent acceptance. | ACC-001/002 | no |
| F-PI-10 | Usability/invocability exists only as `intent.goal`; there is no `kind: outcome` requirement (0 of 7). | baseline counts | no |
| F-PI-11 | No A01–A14 / TST-01–36 mapping in the baseline and no reference to `delivery/denominator-status.json`. `not_applicable: []` is honest (external tracking says "N/A 核定數為 0"), but closure is asserted only outside the artifact. | `applicability`; `acceptance-tracking.md` L3 | no |
| F-PI-12 | Known-bad calibration (empty=1 RED → repair → GREEN) is absent from `expected_evidence`. | MP 486/492; slice 874 | no (T05 plan gate) |
| F-PI-13 | Four-package T05 production obligation is only implied by `product_position`, never stated or accepted. | slice 725, 866 | no |
| F-PI-14 | Source refs under-inclusive: REQ-003 cites only MP although slice 729/874 is normative for LF/CRLF/bare CR; REQ-005 cites only MP although slice 731 requires actual refusal. | REQ-003/005 `source_refs` | no |
| F-PI-15 | `sources` duplicates `intent.source_locators`; two sources of truth for the same hashes. | baseline | no |
| F-PI-16 | REQ-003 merges two independent failure modes (invalid UTF-8; bare CR) into one requirement and one acceptance, reducing per-class diagnosis. | REQ-003 / ACC-003 | no |

**Blocking count: 8.**

---

## 3. Acceptance-oracle determinism

| ACC | Oracle cited | Inputs frozen? | Expected output frozen? | Exit code frozen? | Deterministic? |
|---|---|---|---|---|---|
| ACC-001 | `acceptance.json` + `p01_oracle.py` | yes, 7 `bytes_hex` | yes, `(lines, nonblank)` | yes (0 for measured result) | **YES** |
| ACC-002 | `acceptance.json` | yes (subset) | yes | inherited | YES but redundant (F-PI-09) |
| ACC-003 | `acceptance.json` negatives | **no** (`invalid-utf8` has no `bytes_hex`; `bare-cr` has none) | code yes, exit **no** | **no** (baseline invents 2) | **NO** |
| ACC-004 | `acceptance.json` negatives | **no** (no bytes for four classes) | "documented code" unnamed; exit invented | **no** | **NO** |
| ACC-005 | `acceptance.json` negatives | no | "empty counts" unspecified shape | no | **NO** |
| ACC-006 | `acceptance.json` negative `non-trigger` | **category error**: routing event, not a file | n/a | n/a | **NO** |
| ACC-007 | negatives + target-root hash | no (root snapshot unstable) | hash set undefined vs `__pycache__` | n/a | **NO** |

Only the positive half is a genuine frozen oracle. `p01_oracle.py` is a correct independent re-derivation for the 7 positives (it does not import the target), but it does not cover negatives, effects, or permissions — as the source itself states.

---

## 4. ACC-004 coverage of the four refusal classes

| Class | Named separately? | Input defined? | Observation required? | Verdict |
|---|---|---|---|---|
| `path-escape` | yes | no bytes/locator frozen; test-constructed | "no content read outside root" | named, under-specified |
| `symlink` | yes | no; host may forbid creation | exit 2 + code | named, under-specified |
| **reparse point / junction** | **no** | no | no | **MISSING** |
| `unauthorized-file` | yes | no; note says *inside root, outside scope* | exit 2 + code | **named but semantically contradicted by REQ-004** |
| `directory` | yes | no | exit 2 + code | named, under-specified |

ACC-004 does list the four requested labels separately, which is correct. It fails on (a) reparse points, (b) the unauthorised-file scope contradiction, and (c) absence of frozen inputs/exit codes.

---

## 5. Trace closure and N/A

- **Internal closure: PASS.** Every REQ has at least one `derives` link; every REQ maps to exactly one ACC and every ACC back to one REQ; 7/7 acceptance IDs and 7/7 EVX IDs resolve. No orphan or duplicate IDs.
- **External completeness: FAIL.** Closure is over an incomplete obligation set. O-10, N-07, N-10 and the PEP/sentinel obligations have no node, so the trace proves consistency of the wrong denominator.
- **Granularity:** ACC-001 makes ACC-002 non-discriminating (F-PI-09); REQ-003 bundles two failure modes (F-PI-16).
- **N/A:** `applicability.not_applicable` is `[]`. This is consistent with `delivery/acceptance-tracking.md` L3 ("N/A 核定數為 0") and with `denominator-status.json`, where all A01–A14 are `NOT_QUALIFIED` and all TST are `NOT_EXECUTED`/`DEFERRED_NOT_NA`. **No false N/A was found.** The gap is that the baseline neither carries nor references the A/TST denominator, so the claim "nothing is N/A" is true only by external artifact.

---

## 6. Overclaim check

- The string `PI_READY` does **not** appear in the baseline. There is no `claim`, `qualification`, `VERIFIED`, `QUALIFIED` or `CLOSED` field. On the narrow test the baseline passes.
- It does overclaim one level down: all 7 requirements are `FROZEN`, and the oracle is self-declared `FROZEN` by a source reviewer whose review postdates the freeze timestamp. MP §5.6.1 says the fixture is effective only after T01 ratification, and the source status is `PROPOSED_NOT_APPROVED`. `FROZEN` here is an unsupported authority claim, not a PI_READY claim.
- `F-SRC-BARE-CR` is marked `ACCEPTED` by the maker; acceptance of a source finding belongs to the reviewer/T01, not the maker, though the content was in fact incorporated into REQ-003.

---

## 7. Verdict

**FAIL** (semantic incompleteness; repairable by the maker).

Not HOLD: there is no external capability, authority or resource blockage preventing repair. Not PASS: 8 blocking findings, of which four (F-PI-01, F-PI-02, F-PI-04, F-PI-06) are omitted or weakened source MUST/MUST NOTs, two (F-PI-03, F-PI-05) are security-acceptance gaps on the declared Windows host, one (F-PI-07) is an unsupported freeze, and one (F-PI-08) is a wrong rollback target.

Minimum repair to re-review: add the positive-trigger and anti-hardcoding requirements with acceptance; correct `unauthorized-file` to inside-root/outside-scope; add junction/reparse coverage; freeze per-negative input locators, exit code and observation mode; replace the target-root snapshot with a disposable sentinel plus real PEP readback (and exclude bytecode); set dispositions to OPEN until a real T01/Owner ratification ref exists; correct `pilot/p01` → `pilots/p01/target` and the rollback scope.

---

## 8. Claim ceiling

Today this artifact supports only: **a schema-valid but semantically incomplete candidate PI requirements baseline** (`baseline/1`, `p01-file-stats@0.1.0`). It establishes no `PI_READY`, `PREDEV_READY`, `QUALIFIED`, `VERIFIED`, independent-acceptance or MVP-level claim, and its `FROZEN` dispositions carry no authority. After F-PI-01…08 are repaired and a genuine T01/Owner ratification ref is recorded, it can support at most an `IMPLEMENTED` claim scoped to the P01 target on this host — and only together with real Host PEP observation, a disposable sentinel, runner-generated observations, known-bad RED→GREEN calibration and five-dimension result review; it cannot by itself establish independent acceptance or any T01–T09 closure.
