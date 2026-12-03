# Add optional updated_at to note formatting

## Why

Notes carry no modification time, so downstream views cannot tell when a note
last changed. Existing callers must keep working unchanged.

## What Changes

- `format_note` accepts an optional `updated_at` value and appends it as a third
  field.
- `parse_note` accepts the optional third field and returns it only when present.
- A note without `updated_at` serialises exactly as before.

## Impact

- Affected capability: `notes`
- Affected code: `notes_app/notes.py`, `tests/test_notes.py`
- No new dependency and no storage change.