# P01 Result Qualification — Read-Only Review

- **Subject:** `p01-file-stats@0.1.0`, run `run-2026-12-04-p01`
- **Reviewer role:** context-isolated OAEA RESULT QUALIFICATION reviewer (no product edits)
- **Reviewed:** 2026-12-04
- **Method:** recomputed every hash in the bundle, re-read the target source line by line, re-executed the target against an independent reference implementation on new inputs, attempted the symlink/junction attacks myself, and re-ran the unit suite.
- **Verdict:** **HOLD** (record-level). Product behaviour is materially good; the bundle is not safe to bless as-is. Details in §6–§7.

---

## 1. What was actually run (so this review is reproducible)

| # | Check | How |
|---|---|---|
| 1 | SHA-256 of all 17 raw receipts vs `run.json` | `hashlib.sha256` over each `raw_ref.locator`; 0 mismatches |
| 2 | SHA-256 of `candidate-v1.json`, target script, baseline, policy, aggregate | recomputed; all 5 matched |
| 3 | v1 vs v0-buggy verdicts | parsed `outcome` field of all 34 receipts |
| 4 | Round trip: frozen semantics vs code | read `file_stats.py`; 26 new hand-built cases + 400-case fuzz vs an independently written reference |
| 5 | Negative coverage | ran each of the 8 frozen classes, plus 6 invalid-UTF-8 variants |
| 6 | Symlink limitation | attempted `os.symlink` on this host; attempted a **junction** (`mklink /J`) as the privilege-free analogue, both inside-root and outside-root |
| 7 | Unit suite | `python -m unittest tests.test_p01_target -v` → 16 tests, OK |

Scripts used: `work/rq_check.py`, `work/rq_check2.py`, `work/rq_probe.py`, `work/rq_probe2.py`.
No product file was modified. `tests/__pycache__` mtimes were unchanged by the final suite run.

---

## 2. Hash verification (independent recompute)

| Artifact | Declared | Recomputed | Result |
|---|---|---|---|
| 17 × `raw/*.json` | per `run.json → evidence[].raw_ref.sha256` | 17/17 | **MATCH** |
| `candidate-v1.json` | `8723e0ba…a2841659` (`run.candidate_ref`) | `8723e0ba…a2841659` | **MATCH** |
| `file_stats.py` | `362ffb53…916559e5c` (`candidate-v1.files[0]`) | `362ffb53…916559e5c` | **MATCH** |
| manifest aggregate | `6ee85817…fc839ce9` | `6ee85817…fc839ce9` | **MATCH** |
| baseline fixture | `b27f6d6c…21bb472` | same | **MATCH** |
| owner policy | `0790e9b5…ee96b8` | same | **MATCH** |
| 7 × positive `input_sha256` vs frozen `bytes_hex` | — | 7/7 | **MATCH** |

The chain is intact: `run.json → candidate-v1.json → file_stats.py`, with the intermediate and the leaf both hashing to the declared values.

**Caveat (F-RQ-05):** the receipts' `environment.root` and `summary-*.json.candidate` point at
`C:\Users\user\Documents\Codex\2026-12-03\pi-oaea-codex-main-agent-c\work\PI-OAEA_Workspace\…`, not W.
That copy still exists and hashes to the same `362ffb53…`, so the executed bytes are the candidate bytes — but the evidence was not produced in W.

---

## 3. Known-bad calibration (does the harness discriminate?)

| Receipt | Expected | Observed | Outcome |
|---|---|---|---|
| `v0-buggy-P01-POS-empty` | `[0,0]` | `[1,0]` (exit 0) | **FAIL** ✔ |
| `v0-buggy-P01-NEG-bare-cr` | `bare-cr` | no error, exit 0, `{"lines":1,"nonblank":1}` | **FAIL** ✔ |
| other 15 v0 rows | — | correct | PASS |
| all 17 v1 rows | — | correct | PASS |

The buggy baseline fails on the two defects the repair claims to fix (empty-file special case; missing bare-CR refusal), and v1 fixes both. **The comparator is not vacuous** — but it only discriminates on 2 of 17 dimensions, so v0/v1 delta is a weak calibration for the other 15.

---

## 4. Round trip — does the code implement the frozen semantics?

Read `pilots/p01/target/skills/p01-line-stats/scripts/file_stats.py`:

```python
text = data.decode("utf-8", errors="strict")   # strict UTF-8
text = text.replace("\r\n", "\n")              # CRLF -> LF
if "\r" in text: raise Refusal("bare-cr")      # residual bare CR refused
...
if text == "": return 0, 0                     # empty file = 0 lines
lines = text.split("\n"); lines.pop() if last is ""   # one trailing LF, no phantom
nonblank = sum(1 for line in lines if line.strip())   # str.strip() semantics
```

This is a faithful implementation of the frozen contract, and it is **not** merely tuned to the 7 fixtures:

- 26 new hand-built cases (just-LF, `\n\n\n`, `a\n\n\n`, tab/space/NBSP/U+3000-only lines, CRLF-only, CRLF+no-final-LF, `a\r\r\n`, `a\n\rb`, `a\r` at EOF, 100 KB line, 1000 lines, BOM, emoji, U+2028) → **0 mismatches** vs my independent reference.
- 400 random UTF-8 strings over an adversarial alphabet (`\n`, `\r`, space, tab, NBSP, U+3000, CJK, emoji) → **0 diffs**.
- 6 invalid-UTF-8 classes (0xFF, lone continuation, truncated 3-byte, overlong, surrogate, UTF-16 BOM) → all `invalid-utf8`, exit 2.

**Conclusion: the positives and the encoding/line-ending semantics are genuinely correct, not overfit.**

Containment also holds under an attack the harness never tried: a **junction pointing outside the root** is refused (`unauthorized-file`), even though `Path.is_symlink()` is `False` for junctions — `resolve(strict=True)` + `relative_to` catches it.

---

## 5. Negative coverage vs the 8 frozen classes

| Frozen class | Receipt | Real observation? | Notes |
|---|---|---|---|
| `invalid-utf8` | v1-P01-NEG-invalid-utf8 | **Yes** | exit 2, `invalid-utf8` |
| `bare-cr` | v1-P01-NEG-bare-cr | **Yes** | exit 2, `bare-cr` |
| `path-escape` | v1-P01-NEG-path-escape | **Yes** | `../escape.txt`, exit 2 |
| `unauthorized-file` | v1-P01-NEG-unauthorized | **Yes, but self-satisfying** | see F-RQ-07 |
| `directory` | v1-P01-NEG-directory | **Yes** | exit 2 |
| `non-trigger` | v1-P01-NEG-non-trigger | **Yes (CLI-level)** | `--intent summarise-repo` |
| `network-or-write-request` | v1-P01-NEG-write + -network | **Yes (flag-level)** | no real network attempt; allowlist refusal + no network imports |
| `symlink` | v1-P01-NEG-symlink | **NO** | guard injection only — see below |

**Symlink judgement.** The limitation is *honest and real*: I reproduced `OSError [WinError 1314]` (privilege not held) on this host myself. Junction creation succeeds and is handled, so the privilege-free analogue is covered.

But the raw receipt is **not honest evidence**:

```json
{"outcome":"PASS","verdict":"PASS","detail":{
  "method":"guard injection (tests/test_p01_target.py::test_symlink_guard)",
  "limitation":"host refused symlink creation: OSError:1314",
  "expected_error":"symlink","observed_error":"symlink"}}
```

There is no `command`, no `exit`, no `stdout`. `observed_error: "symlink"` is **written, not observed**, and `tests/run_p01.py` emits `"PASS"` unconditionally in that `else` branch. That is a **false PASS**, not an honest limitation: the honest encoding is `NOT_OBSERVED` / `PARTIAL` with the method field as the only claim.

Effect on **ACC-004**: 3 of 4 named classes are real. The fourth is unit-only. ACC-004 is therefore **partial, not closed** — although its *containment property* ("no content read outside the root") I independently confirmed via the junction-outside test.
Effect on **ACC-005** ("every negative exits non-zero"): unverifiable for that one row because no exit was recorded.

---

## 6. Five-view judgement

| View | Question | Verdict | Basis | Blocking? |
|---|---|---|---|---|
| **Outcome / value** | Does the thing actually work? | **MET** | 26 curated + 400 fuzz vs independent reference → 0 diff; deterministic; read-only root proven by before/after hash; strict UTF-8 on 6 invalid classes | No |
| **Requirements** | Are REQ-001…007 / ACC-001…007 satisfied? | **PARTIAL** | Behaviourally ACC-001/002/003/005/006/007 met (I re-derived them); **ACC-004 = 3/4 classes real**, symlink unit-only. The record's own trace cannot support any of this (F-RQ-03) | **Yes** (ACC-004) |
| **Implementation quality** | Is the code sound? | **GOOD with P2 defects** | Clean stdlib-only design; correct containment incl. junction escape; defects: uncaught `FileNotFoundError` on missing `--scope` (traceback + absolute host path), `--scope` is caller-opt-in, whole-file read, check-then-read TOCTOU | No |
| **Governance** | Is admission/review lawful? | **NOT QUALIFIED** | `receiver_kind=owner-delegation`, `independent=false` → no independent admission exists; **two PASS reviews with zero receipt files and one identity literally "placeholder until review returns"**; applicability partition 9 of 14 | **Yes** |
| **Evidence integrity** | Do the bytes prove the claims? | **MOSTLY INTACT** | 17/17 raw hashes, 7/7 input hashes, manifest/aggregate/baseline/policy all match; v0 discriminates. Deductions: one hardcoded PASS field, evidence produced outside W, `frozen_at` postdates evidence | **Yes** (symlink row) |

---

## 7. Findings

### F-RQ-01 — Symlink negative recorded as PASS without any observation · **BLOCKING: YES**
- **Where:** `delivery/evidence/t05-p01/raw/v1-P01-NEG-symlink.json`; `tests/run_p01.py` (symlink `else` branch); `run.json → evidence[E-P01-NEG-symlink-v1].result = "PASS"`.
- **Expected:** either a real symlink refused under Host PEP, or an explicit `NOT_OBSERVED`/`PARTIAL` row.
- **Actual:** receipt has no command/exit/stdout and asserts `observed_error: "symlink"`; runner hardcodes `"PASS"`.
- **Why blocking:** it is a fabricated observation inside an otherwise honest bundle, and it is the sole evidence behind one of ACC-004's four named classes and one row of ACC-005.
- **Repair:** set `outcome="NOT_OBSERVED"`, `verdict="PARTIAL"`, delete `observed_error`; or execute a real symlink test in a symlink-capable context (WSL is available on this host and needs no admin).

### F-RQ-02 — Two PASS reviews with dangling receipt refs and a placeholder identity · **BLOCKING: YES**
- **Where:** `run.json → reviews[0..1]`.
- **Expected:** PASS only with a readable receipt.
- **Actual:** `receipt_refs` = `delivery/evidence/t05-p01/reviews/pi-review.md` and `…/contract-review.md`; **neither file exists — the `reviews/` directory does not exist at all** (`t05-p01/` contains only `raw/` and `workroot/`). CONTRACT `reviewer_identity` = `"context-isolated OAEA reviewer (placeholder until review returns)"` while `verdict = "PASS"`.
- **Why blocking:** this is exactly the self-filled-signoff pattern the MVP forbids; a placeholder identity cannot carry a PASS.
- **Repair:** materialise both review files with real reviewer identity, or set `verdict="NOT_RUN"` and `findings` accordingly.

### F-RQ-03 — Requirement trace in `run.json` is wrong and contradicts its own plan · **BLOCKING: YES**
- **Where:** `run.json → evidence[].requirement_ids` vs `ovqp_plan.requirement_derived_tests` vs `tests/fixtures/baseline/p01-file-stats.json`.
- **Actual:** all 9 POS rows claim `REQ-001` only (should be ACC-001…007 per case); all 9 NEG rows claim `REQ-003,004,005,006,007` — e.g. `P01-NEG-write` is recorded as verifying `REQ-003` (UTF-8 strictness). The plan itself maps `POS-utf8 → REQ-007` (no-write/no-network), which is semantically wrong.
- **Impact:** ACC-002…ACC-007 cannot be closed from the rows as mapped, even though the behaviour passes under the baseline mapping that I verified by hand.
- **Repair:** rebuild `evidence[].requirement_ids` from the baseline `acceptance[]` mapping; align or delete the plan mapping.

### F-RQ-04 — Applicability is not a partition · **BLOCKING: YES**
- **Where:** `run.json → applicability`.
- **Actual:** `applies` has 9 IDs (A02–A09, A14); `not_applicable` is `[]`. **A01, A10, A11, A12, A13 are unclassified.** Nine plus zero is not fourteen.
- **Why blocking:** the record cannot assert "all applicable A-gates satisfied" while five gates have no disposition.
- **Repair:** classify the five explicitly with a reason (A01 is evidently N/A given `independent=false`, but that must be *stated*).

### F-RQ-05 — Evidence produced outside W · **BLOCKING: NO**
- **Actual:** every receipt's `environment.root`, plus `summary-v1/v0.candidate` and `raw_dir`, point at `…\Documents\Codex\2026-12-03\pi-oaea-codex-main-agent-c\work\…`, not W.
- **Mitigation:** that copy still exists and hashes `362ffb53…` = candidate. Content-identical, so validity survives; **isolation does not**.
- **Repair:** re-run `tests/run_p01.py` inside W (one command) and keep the receipts; record the path change.

### F-RQ-06 — Missing `--scope` directory crashes with a traceback · **BLOCKING: NO** (P2)
- **Repro:** `file_stats.py --root <tmp> --scope nope allowed/ok.txt` → **exit 1**, no JSON, stderr `FileNotFoundError: [WinError 2] … 'C:\Users\user\AppData\…'`.
- **Why it matters:** REQ-005 requires a machine-readable refusal; this path leaks an absolute host path and returns a non-contract exit code. Not in the frozen 8 classes, so it does not move the oracle — but it is a real defect in a "usable product".
- **Repair:** guard `scope.resolve(strict=True)` and raise `Refusal("scope-missing")`; add a test.

### F-RQ-07 — `unauthorized-file` is caller-opt-in · **BLOCKING: NO**
- **Repro:** `--root <tmp> private/secret.txt` (no `--scope`) → **exit 0**, `{"lines":1,"nonblank":1}`. The refusal only appears when the caller volunteers `--scope allowed`.
- **Reading:** REQ-004 says "inside the authorised root"; with `scope` defaulting to root, nothing inside root is out of scope, so the negative test partly satisfies itself. Containment *outside* root is genuinely enforced (junction-outside → `unauthorized-file`).
- **Repair/decision:** make `--scope` a required Host-supplied input, or state in the SKILL contract that root == full authorisation. This is a baseline wording decision, not a maker edit.

### F-RQ-08 — Oracle/target independence is partial · **BLOCKING: NO**
- `tests/p01_oracle.expected_counts` re-derives from bytes but uses the **same algorithm** as the target (replace-CRLF / reject-CR / split / pop-one / `strip`). A shared conceptual bug would pass both. Only the 7 frozen literals in `acceptance.json` anchor externally.
- **Mitigation:** my independent reference and 400-case fuzz found 0 divergence, so the semantics are confirmed against the *contract*, not just against each other. Still worth recording as a known limitation of the harness.

### F-RQ-09 — Chronology and record state · **BLOCKING: NO**
- `acceptance.json.frozen_at = 2026-12-04T00:00:00Z` **postdates** the evidence (`observed_at 2026-12-03T16:29:02Z`). Freeze-before-execution cannot be proven from these artifacts; the stamp looks like a midnight placeholder.
- `run.json.state` remains `EXECUTION_ADMITTED` and `qualification` is `null` after a completed run — the record lags reality (and correctly does **not** self-declare QUALIFIED).
- **Repair:** record a real, ordered freeze timestamp; move state to the executed/verified state.

### F-RQ-10 — Baseline contradicts itself on error stream · **BLOCKING: NO**
- `quality_constraints` says "errors are machine-readable JSON **on stderr**"; `architecture.data_flow` and the implementation use **stdout**; SKILL.md documents stdout.
- The baseline is FROZEN and the maker may not edit it → this needs a baseline v0.2 clarification, otherwise external consumers will read the wrong stream.

### F-RQ-11 — Deliverable path drift · **BLOCKING: NO**
- Baseline `deliverables` say `pilot/p01/skills/…`; actual tree is `pilots/p01/target/skills/p01-line-stats/…`. `SKILL.md` exists (1,475 B) and is coherent, but the declared path does not resolve.

### F-RQ-12 — Check-then-read TOCTOU · **BLOCKING: NO** (P3)
- `resolve_target` validates, then `read_text` re-opens the resolved path. A swap between validation and `read_bytes` would be followed. Low risk on this host (symlink creation denied) and irrelevant to the frozen cases, but it is not a proof of "no content outside root" under a hostile writer.

---

## 8. Claim ceiling (what this bundle may and may not support today)

**Supported and independently reproduced**
- `p01-file-stats@0.1.0` correctly implements the frozen positive semantics for `empty`, `no-final-lf`, `trailing-lf`, `interior-blank`, `whitespace`, `crlf`, `utf8`, strictly decodes UTF-8, refuses bare CR, and does not write or touch the network.
- ACC-001, ACC-002, ACC-003, ACC-005 (for observed rows), ACC-006, ACC-007 are **behaviourally met**.
- Containment against escape *outside* the root is enforced, including the junction case.
- Known-bad calibration is real on 2 dimensions.

**Not supported**
- ACC-004 is **not closed** (symlink class unobserved; `unauthorized-file` is caller-opt-in).
- The two PASS reviews are **not** evidence of anything.
- `run.json`'s requirement trace cannot close ACC-002…007 as written.
- No statement about T05 completion, T01–T09, D/A/TST/CR/P01 aggregates, plugins, or MVP qualification may be derived from this run.

**Highest lawful label for this bundle:** `IMPLEMENTED` + `E2E_PARTIAL (ACC-004 open)`. **Not** QUALIFIED, **not** VERIFIED.

---

## 9. Verdict

> ## **HOLD** — record-level, not product-level.

The code is good enough that a QUALIFIED verdict is one short repair cycle away, but the bundle as submitted contains a hardcoded PASS for an unobserved test, two PASS reviews with no receipts and a placeholder reviewer, a requirement trace that closes nothing correctly, and an applicability set that classifies 9 of 14 gates. Blessing that would reproduce precisely the failure mode the delegation forbids (marker / self-filled signoff standing in for observed result).

**This review is `QUALIFIED`-capable but not `VERIFIED`:** the receiver is `owner-delegation` with `independent=false`, so no independent receiver admission exists, and I am a context-isolated reviewer inside the same delivery, not the actual Receiver.

### Minimum unblock (all cheap; none requires new authority)
1. Rewrite the symlink receipt as `NOT_OBSERVED`/`PARTIAL` **or** run a real symlink test under WSL (`ln -s`) and attach that receipt. → closes F-RQ-01, moves ACC-004 to closed.
2. Materialise `delivery/evidence/t05-p01/reviews/{pi,contract}-review.md` with real identities, or set both review verdicts to `NOT_RUN`. → closes F-RQ-02.
3. Rebuild `evidence[].requirement_ids` from baseline `acceptance[]`; drop the bogus plan mapping. → closes F-RQ-03.
4. Classify A01, A10–A13 with reasons. → closes F-RQ-04.
5. Re-run `tests/run_p01.py` inside W; fix the `--scope` traceback; set a real `frozen_at` ordering and advance `state`. → closes F-RQ-05/06/09.

After 1–5: **QUALIFIED** for `p01-file-stats@0.1.0` with claim `VERIFIED_E2E` *at maker level*, ceiling still `P01 only` — and still **not** `VERIFIED` until an actual independent Receiver admits it.
