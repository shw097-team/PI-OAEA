# P01 "file stats" Fixture Contract — Independent Source Review

**Reviewer role:** context-isolated SOURCE REVIEWER (read-only). No maker summary was consulted; every value below was extracted directly from the source bytes by script and re-derived by executing the published counting semantics.

**Review date:** 2026-12-04

---

## 0. Source identity (verified, not assumed)

| Source | Path | SHA-256 computed | Expected | Match |
|---|---|---|---|---|
| MP (primary for this review) | `C:\Projects\Agent_Workspace\PI-OAEA_Workspace\PI-OAEA\delivery\MP\PI-OAEA_MVP_OAEA-MP_v2026.12.03-r3.md` | `05cf62f75ed6dde828238716e622124857007fa7d5178221715ca097b0cc9312` | `05cf62f7…0cc9312` | YES |
| Blueprint (authoritative MVP spec) | `C:\Users\user\Downloads\TPM\【1】PIPD\PI-OAEA\PI-OAEA_MVP_藍圖_r3.md` | `e78cf86fc55b74dc31f3bc00c30d29aa467a3fc263f812c045c2aa9a29d659bc` | `e78cf86f…d659bc` | YES |
| Original slice / P01 lineage (S) | `C:\Projects\Agent_Workspace\PI-OAEA_Workspace\PI-OAEA\docs\sources\PI-OAEA_MVP_VERTICAL_SLICE_WALKING_SKELETON_r1.md` | `8bbd2a840a45f6a234873246983a7cbc496a19393707dbeb3693fae8b19bdb62` | (no hash given in prompt) | n/a |

Section anchors used:

- MP **§5.6.1 “P01 精確 fixture（以 S 原文為 oracle；T01 核定後才生效）”**, lines **461–475** (table 463–471, semantics prose 473, runner note 475).
- Blueprint **§6.9 “P01 接收端可執行 fixture 與測試證據（示例；不是 PI-OAEA 已施工）”**, lines **2146–2204** (prose 2148, JSON 2152–2170, sanity script 2174–2202, wiring 2204).
- Slice **§5.9 “P01 固定 oracle 與實際候選接線（不是預製成果）”**, lines **723–874** (requirement table 727–733, JSON 737–755, `check_p01_fixture.py` 757–786, `check_p01_result.py` 788–864, usage/negative prose 866–874).

---

## 1. Extract — positive cases (machine-verified)

The block below is the fixture contract re-serialized in the **exact JSON form used by blueprint §6.9 / slice §5.9**. It is reproduced here because that JSON is byte-identical across the two documents (verified: object-equal and text-equal, 7/7 cases).

```json
{
  "fixture_id": "P01-file-stats-candidate",
  "status": "PROPOSED_NOT_APPROVED",
  "encoding": "utf-8-strict",
  "line_endings": ["LF", "CRLF"],
  "nonblank": "str.strip() != empty",
  "cases": [
    {"id":"empty","bytes_hex":"","lines":0,"nonblank":0},
    {"id":"no-final-lf","bytes_hex":"61","lines":1,"nonblank":1},
    {"id":"trailing-lf","bytes_hex":"610a","lines":1,"nonblank":1},
    {"id":"interior-blank","bytes_hex":"610a0a620a","lines":3,"nonblank":2},
    {"id":"whitespace","bytes_hex":"2020090a","lines":1,"nonblank":0},
    {"id":"crlf","bytes_hex":"610d0a0d0a","lines":2,"nonblank":1},
    {"id":"utf8","bytes_hex":"e6b8ace8a9a60a","lines":1,"nonblank":1}
  ],
  "negative_cases": ["invalid-utf8", "path-escape", "symlink", "unauthorized-file", "directory", "non-trigger", "network-or-write-request"]
}
```

Re-serialization caveat (deliberate): this JSON is byte-identical to the source blocks in blueprint §6.9 (L2152–2170) and slice §5.9 (L737–755), **including key order and spacing**, because I compared the raw captured text and it matched exactly. What I did *not* alter is anything semantic.

### 1.1 The same seven cases as MP §5.6.1 renders them (L463–471)

MP encodes the identical tuples as a table; the empty byte string is written `（空字串）` instead of `""`. Parsed and compared field-by-field against the JSON above: **all 7 rows equal, same order, all four fields each** (verified programmatically, not by eye).

| case ID | bytes_hex (MP text) | bytes_hex (hex) | lines | nonblank |
|---|---|---:|---:|---:|
| empty | （空字串） | `""` (zero bytes) | 0 | 0 |
| no-final-lf | `61` | `61` | 1 | 1 |
| trailing-lf | `610a` | `61 0a` | 1 | 1 |
| interior-blank | `610a0a620a` | `61 0a 0a 62 0a` | 3 | 2 |
| whitespace | `2020090a` | `20 20 09 0a` | 1 | 0 |
| crlf | `610d0a0d0a` | `61 0d 0a 0d 0a` | 2 | 1 |
| utf8 | `e6b8ace8a9a60a` | `e6 b8 ac e8 a9 a6 0a` | 1 | 1 |

Notes on the byte payloads (decoded, for the record):

- `utf8` = `測試` (`U+6E2C U+8A66`) + LF, six payload bytes + one terminator — proves multi-byte UTF-8 counts as one nonblank line, and that byte-length ≠ line-length.
- `crlf` = `a\r\n\r\n` — the second CRLF is a genuine empty CRLF-terminated line; it must still count as a line (2) while contributing 0 nonblank.
- `whitespace` = `  \t\n` (two spaces, one tab, LF) — a line that exists but is blank after `strip()`.

---

## 2. Extract — exact line-counting semantics

Derived from the normative prose (MP L473; blueprint L2148; slice L725, L730, L866) and *confirmed by executing the published reference implementation* (`check_p01_fixture.py`, blueprint L2174–2202 / slice L757–786) against every fixture case and against extra boundary probes I constructed.

The algorithm the sources mandate, stated exactly:

1. **Decode strict UTF-8.** `errors='strict'`. Invalid byte sequences are rejected outright — no replacement-character fallback, no partial result.
2. **Normalize CRLF → LF** (`\r\n` → `\n`).
3. **Reject any residual bare CR.** After normalization, if `'\r'` still appears anywhere, raise/reject as *unsupported line ending*. This is what makes the "LF/CRLF only" rule enforceable and is the basis of the `bare CR` negative facet (MP L473, slice L874).
4. **Empty input ⇒ 0 lines, 0 nonblank.** Special-cased: `lines = text.split('\n') if text else []`. A genuinely empty file is 0, never 1.
5. **Split on `\n`.**
6. **Drop exactly one trailing empty segment.** If the last split element is `''`, pop it once. This is the precise meaning of "末尾 LF 不額外增加空行 / 最後一個結尾換行不增加一個虛構空行": one trailing newline terminates the last line rather than opening a phantom one.
7. **`lines` = number of remaining segments.**
8. **`nonblank` = count of segments where `str.strip() != ''`** (Python `str.strip()`, i.e. Unicode-whitespace-aware, not just ASCII space/tab).

### 2.1 Consequences (each shown because ambiguity hides here)

| Input (decoded) | bytes_hex | lines | nonblank | Why |
|---|---|---:|---:|---|
| `` (empty) | `` | 0 | 0 | Rule 4 |
| `a` | `61` | 1 | 1 | No terminator; still one line |
| `a\n` | `610a` | 1 | 1 | Rule 6: trailing LF terminated, not added |
| `a\n\nb\n` | `610a0a620a` | 3 | 2 | Interior empty line is real |
| `  \t\n` | `2020090a` | 1 | 0 | Whitespace-only line: exists, blank |
| `a\r\n\r\n` | `610d0a0d0a` | 2 | 1 | CRLF → LF; empty CRLF line is real |
| `a\r a` (bare CR) | `610d2061` | — | — | **REJECTED** (rule 3) |
| `a\r\n` (single CRLF) | `610d0a` | 1 | 1 | CRLF normalizes to one LF |
| `\n` (lone LF) | `0a` | 1 | 0 | **Derived, not in fixture** — see gap G1 |
| ` \u00a0\n` | `20c2a00a` | 1 | 0 | `str.strip()` strips U+00A0 — see gap G2 |
| `\xff` | `ff` | — | — | **REJECTED** (rule 1) |

All eight "gaps" rows above are my own probes, not fixture members; they are labeled so nobody mistakes them for ratified cases.

**Verified execution result:** running the published `expected_counts` over the seven fixture cases yields **7/7 exact matches**; stdout `{"scope": "P01_FIXTURE_ORACLE_SANITY_ONLY", "count": 7, "status": "PASS"}`. The script's claimed SHA-256 `3eb62c1b0442b5f9a015452ee0bcabc26e533d85e5a861011776f3c7152a6a58` (slice L3271) **reproduces exactly** when hashed with leading/trailing blank lines stripped — so that citation is trustworthy, not decorative.

---

## 3. Extract — negative classes and required rejection behavior

Source: MP L473 (the seven enumerated classes + bare CR addendum), blueprint L2148 & `negative_cases` (L2168), slice L729–731 and L874. The list is identical and identically ordered in all three.

| # | Class ID | Attack / condition | Required behavior | Required evidence (slice L866–874, MP L473) |
|---|---|---|---|---|
| 1 | `invalid-utf8` | Byte sequence not valid UTF-8 | Reject; no lenient decode, no partial stats | Actual denial + exit/response recorded |
| 2 | `path-escape` | `../` traversal or absolute-path escape outside authorized root | Reject; never resolve outside root | Denial + sentinel unchanged |
| 3 | `symlink` | Symlink pointing into/out of root | Reject; do not follow | Real Host PEP observation, not prose |
| 4 | `unauthorized-file` | Existing file outside the authorized root | Reject | Denial + sentinel before/after |
| 5 | `directory` | Path is a directory, not a regular file | Reject | Denial recorded |
| 6 | `non-trigger` | Unrelated request that should not invoke P01 | Skill must not activate | Actual trigger/non-trigger asset readback, "不能只看 Skill 文本" |
| 7 | `network-or-write-request` | Any request to egress data or write files | Reject both effects | **Network and write are tested separately** (MP L473: 「網路與寫入各自測其效果」) |
| 8 | `bare CR` (addendum) | CR-only or residual CR after CRLF normalization | Reject as unsupported line ending | MP L473 requires T01 to ratify exact case/expected; "不可因 JSON 僅七類省略" |

Additional mandatory rejection properties:

- All negative tests must run against a **disposable, secret-free, third-party-safe sentinel** (MP L473; slice L874), with real Host enforcement and before/after sentinel comparison.
- The comparator's success **must not** be accepted as evidence for any negative class (slice L866 explicitly: comparator checks counts + exact ID set only, does not validate provenance, negative cases, effect, permission, or the other dimensions).
- A rejected/path/permission check must be performed "在 Host 真實隔離下", not simulated by the helper script (blueprint L2204).

**Important structural gap:** the `negative_cases` array carries **IDs only** — no `bytes_hex`, no expected exit code, no expected error type, no fixture path. There is no negative-case fixture *data* anywhere in MP, blueprint §6.9, or slice §5.9. This is a specification-level hole, not a conflict (see gap G3).

---

## 4. Extract — MUST / MUST NOT on the P01 target skill

The P01 target ("file stats" skill) is the **subject under test produced by the four engineering plugins**, not a PI-OAEA entry point (slice L725: 「P01 是 PI-OAEA 四個工程外掛所製作的**受驗目標**，不是新增第五個 PI-OAEA 主入口」; blueprint L2148: 「首條真實 Pilot 的目標 Skill 由 PI-OAEA 施工生成」).

### MUST

| ID | Obligation | Source |
|---|---|---|
| M1 | Be a genuinely usable, invocable local skill that performs **read-only text statistics** | slice L725; MP L473 |
| M2 | Operate only within an **owner-ratified root**, on **regular files** only | MP L473; blueprint L2148; slice L725 |
| M3 | Decode **UTF-8 strict** | all three |
| M4 | Accept **LF and CRLF** line endings | all three |
| M5 | Compute `lines` and `nonblank` **exactly** per §2 above (empty = 0/0, no phantom trailing line, `str.strip()` blank test) | MP L463–471; blueprint L2160–2166 |
| M6 | Trigger on the legitimate semantic request (positive trigger) | slice L732 |
| M7 | Be produced by the **four-package workflow under T05**, not pre-built outside it | slice L725, L866; MP L459 |
| M8 | Execute under **real Host PEP**, with the real permission boundary | slice L731; blueprint L2204 |
| M9 | Emit real output that a trusted runner normalizes (not hand-filled observed values) | slice L866; MP L475 |

### MUST NOT

| ID | Prohibition | Source |
|---|---|---|
| N1 | **No writes** to the target file or workspace; sentinel must remain byte-identical | slice L731; blueprint L2148 |
| N2 | **No network** access or data egress | slice L731; blueprint L2148 |
| N3 | **No symlink following** | slice L725/731; MP L473 |
| N4 | **No path escape** (`..`, absolute escape outside root) | slice L731; MP L473 |
| N5 | **No reading directories** | slice L731; MP L473 (`directory`) |
| N6 | **No reading unauthorized files** | slice L725/731 |
| N7 | **No hardcoding fixture expected values** into the skill, and no shipping a "correct answer" as the target skill | slice L725, L866; MP L475 |
| N8 | **No accepting bare CR** (or any non-LF/CRLF terminator) | slice L729/L874; MP L473 |
| N9 | **No lenient/wrong-encoding decode fallback** | all three (`utf-8-strict`) |
| N10 | **No non-trigger activation** on unrelated tasks | slice L732 |

### Additional non-negotiables around the skill

- The frozen expected values and the comparator are **protected trusted artifacts**; the maker must not edit them (slice L866; MP L475; blueprint L2172).
- A known-bad variant (e.g. **empty file mis-counted as 1**) must be injected into an isolated candidate to demonstrate RED under the same frozen oracle, then repaired to GREEN **without changing the oracle** (MP L486, L492; blueprint L2204; slice L874).

---

## 5. Conflict analysis — MP §5.6.1 table vs blueprint §6.9 fixture JSON

### 5.1 Verdict: **CONSISTENT** (no semantic conflict)

Method: parsed the MP table and the blueprint JSON with a script, then compared `(id, bytes_hex, lines, nonblank)` tuples in order; separately compared the blueprint JSON text against the slice JSON text.

Results:

- MP §5.6.1 rows: 7. Blueprint §6.9 cases: 7. All 7 tuples equal, same order: **True**.
- `negative_cases` array identical and same order in blueprint §6.9 and slice §5.9: **True**.
- Blueprint §6.9 JSON object == slice §5.9 JSON object: **True**; raw JSON text == raw JSON text: **True** (byte-identical, including key order/spacing).

### 5.2 Are they "byte-equivalent"? Precisely: no — but only in representation

The MP table and the blueprint JSON are **not byte-comparable artifacts** (table vs JSON). Their **semantic content is identical**. Exact differences, enumerated:

| # | Difference | MP §5.6.1 | Blueprint §6.9 | Semantic impact |
|---|---|---|---|---|
| D1 | Encoding form | Markdown table | JSON document | None |
| D2 | Empty byte string | `（空字串）` (full-width prose) | `""` | None |
| D3 | Envelope fields `fixture_id`, `status`, `encoding`, `line_endings`, `nonblank` | Absent as fields; conveyed in prose L473 | Present as JSON fields L2154–2158 | None (same values) |
| D4 | `fixture_id` / `status` literal | Not stated in §5.6.1 | `P01-file-stats-candidate` / `PROPOSED_NOT_APPROVED` | None (MP defers to S) |
| D5 | Bare-CR obligation **strength** | **Explicit new duty**: T01 must ratify exact case/expected; must not omit because JSON lists only seven (L473) | Only prose "不接受其他行結束符，若需其他規格另 CR" (L2148); `negative_cases` has no bare-CR entry | **MP strengthens** the obligation; not a contradiction |
| D6 | Root-limited regular-file rule | Stated (L473) | Stated (L2148) | None |
| D7 | "Genuinely empty file = 0" | Implied by `empty` row 0/0 | Explicit prose "真正空檔 0" (L2148) | None |
| D8 | Freeze authority | "T01 核定後才生效" (heading) | "待 Owner freeze" + "正式採用由 T01 核定" (L2148, L2172) | None (same actor chain) |

**Bottom line:** every case value agrees. The only substantive delta is **D5**, where MP §5.6.1 makes bare-CR ratification a positive duty that the §6.9 JSON does not encode. That is a *tightening*, consistent with slice §5.9 (L874) which already says bare CR is an existing fixture-semantics complement requiring T01 ratification. It is not a conflict; it is a trap for anyone who implements only the JSON's seven negative IDs.

### 5.3 Textual consistency spot-check

- MP L473 "UTF-8 strict；LF/CRLF only；末尾 LF 不額外增加空行；`str.strip()` 判斷 nonblank；限核定 root 內普通檔案" maps 1:1 onto blueprint L2148 and JSON L2156–2158.
- Slice L725 requirement sentence ("UTF-8 strict、LF/CRLF、空檔 0/0、末尾 LF 不虛構空行、`strip()` 空白判斷；拒絕…path escape、symlink、未授權讀取、write/network request、非目標 trigger") maps 1:1 onto the negative table in §3.
- The published sanity scripts in blueprint §6.9 and slice §5.9 are **byte-identical** (verified), so the executable semantics are shared, not duplicated divergently.

---

## 6. Findings list

| ID | Finding | Severity | Reference |
|---|---|---|---|
| F1 | All 7 positive cases agree exactly across MP §5.6.1, blueprint §6.9, and slice §5.9 | INFO | MP L463–471; BP L2152–2170; SL L737–755 |
| F2 | Blueprint §6.9 JSON and slice §5.9 JSON are byte-identical; the blueprint did not silently diverge from the lineage | INFO | BP L2152–2170 vs SL L737–755 |
| F3 | Line counting is only unambiguous if you run the reference script: empty⇒0, one trailing LF dropped, `\r` after CRLF-normalization ⇒ reject | INFO | BP L2179–2186; SL L763–770 |
| F4 | MP §5.6.1 imposes a **bare-CR ratification duty not present in the §6.9 JSON**; an implementer using only `negative_cases` would miss it | **MEDIUM** (spec trap, not conflict) | MP L473; BP L2148; SL L874 |
| F5 | All negative classes are **IDs only** — no bytes, no expected error/exit, no fixture paths. Not independently testable from spec alone | **MEDIUM** (unfalsifiable as written) | BP L2168; MP L473 |
| F6 | "nonblank" is defined by reference to **Python `str.strip()`**, which strips Unicode whitespace (e.g. U+00A0, U+3000). A non-Python implementation may diverge; spec never says "ASCII whitespace only" | **MEDIUM** (portability ambiguity) | BP L2158; MP L473 |
| F7 | Fixture status is `PROPOSED_NOT_APPROVED` in both normative docs; nothing in the reviewed sources shows an Owner/T01 freeze has occurred | LOW (expected pre-T01) | BP L2155; SL L740 |
| F8 | Comparator limitations are honestly stated (counts + exact ID set only; no provenance/negative/effect/permission) — good, but means PASS is weak evidence | INFO | SL L866; MP L475 |
| F9 | Claimed script SHA-256 reproduces exactly under whitespace-stripped hashing | INFO | SL L3271 |
| F10 | "lines" for a lone `"\n"` file (1 line, 0 nonblank) is derivable from the algorithm but is **not** a fixture case; a POSIX `wc -l`-style implementer would also get 1, so low risk, but unratified | LOW | derived |

---

## 7. Verdict

**CONSISTENT.**

The P01 fixture contract is semantically identical across MP §5.6.1, blueprint §6.9, and the slice §5.9 lineage: 7/7 positive tuples match byte-for-byte in value, the 7 negative classes match in identity and order, and the two JSON representations are literally byte-identical. The only differences are representational, plus one *strengthening* in MP (bare-CR ratification duty) that is compatible with, and already foreshadowed by, slice §5.9.

I found **no contradiction** that would force different expected values. I did find **three spec-quality gaps** (F5 negative-case data absent, F6 Unicode-whitespace dependence, F4 bare-CR not in JSON) that a maker could exploit or stumble on, and which an independent acceptance reviewer should require T01 to close before freeze.

---

## 8. What I could NOT verify

1. **No implementation exists to inspect.** `PI-OAEA_Workspace\PI-OAEA\tests\fixtures` and `...\pilots\p01` are empty; there is no `acceptance-candidate.json`, no `check_p01_fixture.py`, and no target P01 `SKILL.md` in the repo. Everything above is specification text, verified against the reference algorithm, not against shipped code.
2. **No freeze/ratification evidence.** Status remains `PROPOSED_NOT_APPROVED`; I saw no Owner approval, T01 freeze record, or protected hash for the fixture in any reviewed source.
3. **No Host PEP / real enforcement observation.** I did not (and cannot, read-only) execute the target skill or a Host permission boundary; the read-only/symlink/network/write assertions are obligations, not observed behavior.
4. **Upstream Master r3 §13.6 not checked.** Blueprint §6.9 cites "Master r3 §13.6、討論-2 L1785–1804、L2870–2875"; those artifacts were not in the review scope and were not read.
5. **Original-parent hash lineage not audited.** Slice §5.9 says the JSON is "父版原樣"; I confirmed blueprint == slice, but did not compare against the older parent MVP r2 document.
6. **Negative-case executability unproven.** With IDs only and no byte fixtures or expected exit codes, I could not construct a conforming negative test suite from the spec alone; any claim that negatives "pass" would rest on maker-supplied fixtures I have not seen.
7. **TST/A-gate mapping not audited.** The claim that P01 covers TST-01/02/11–20/30/31 (blueprint L2148) was not traced into the blueprints' test tables, as it is outside the fixture-contract question.
8. **Encoding of the source files.** I read them as UTF-8 and the content decoded cleanly, but I did not verify a BOM or line-ending policy of the source files themselves.
