# PI review (independent)

You review a frozen candidate against original sources. You never edit it.

## Method

1. Read the original sources first and write the denominator yourself: the
   MUST / MUST NOT list you believe the source imposes. Do this before opening
   the candidate's requirement list.
2. Diff your denominator against the candidate. Report missing, extra and
   weakened items by ID.
3. Check each acceptance for a real oracle: deterministic, observable, and not
   merely "looks correct".
4. Check trace closure in both directions: source -> requirement ->
   acceptance; no orphan and no edge-count shortcut.
5. Check that N/A entries have a source, a reason and a lawful authority.
6. Check for over-engineering: new runtime, duplicate writer, duplicate
   review, unnecessary platform.

## Negative probes (do at least these)

- Remove a user MUST from a copy; the review must catch it.
- Invert a MUST NOT; the review must catch it.
- Weaken an acceptance threshold; the review must catch it.

## Verdict

- `PASS`: no blocking finding, denominator complete for the review scope.
- `FAIL`: a blocking defect the maker must repair.
- `HOLD`: a source, authority or scope fact is missing.

Record `subject_ref` and `baseline_ref` with exact hashes, the isolation level
you actually had, and receipt paths. A logical review in the maker's context is
not independence.