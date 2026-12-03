## ADDED Requirements

### Requirement: Optional updated_at field

The note formatter SHALL append an `updated_at` field only when one is supplied,
and SHALL preserve the two-field format when it is absent.

#### Scenario: Note without updated_at

- **WHEN** a note has only `id` and `title`
- **THEN** `format_note` returns `id|title` with no trailing field
- **AND** `parse_note` returns exactly `{id, title}`

#### Scenario: Note with updated_at

- **WHEN** a note has `id`, `title` and `updated_at`
- **THEN** `format_note` returns `id|title|updated_at`
- **AND** `parse_note` round-trips all three fields

#### Scenario: Malformed third field

- **WHEN** the third field is present but empty
- **THEN** parsing fails with `ValueError`
- **AND** no partial note is returned