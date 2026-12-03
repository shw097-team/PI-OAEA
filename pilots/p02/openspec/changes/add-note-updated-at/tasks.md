## 1. Proposal

- [x] 1.1 Capture the backward-compatibility requirement.
- [x] 1.2 Validate the change with OpenSpec strict mode.

## 2. Implementation

- [x] 2.1 Extend `format_note` with an optional `updated_at`.
- [x] 2.2 Extend `parse_note` to return `updated_at` only when present.
- [x] 2.3 Keep the legacy two-field round trip byte-identical.

## 3. Verification

- [x] 3.1 Run the baseline suite unchanged.
- [x] 3.2 Add tests for the new field and for the legacy path.