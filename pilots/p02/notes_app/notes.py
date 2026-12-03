"""Small brownfield sample: note parsing and formatting."""
from __future__ import annotations


def parse_note(raw: str) -> dict:
    """Parse 'id|title' or 'id|title|updated_at' into a note dict."""
    parts = raw.split("|")
    if len(parts) not in (2, 3):
        raise ValueError("note must be id|title or id|title|updated_at")
    note_id = parts[0].strip()
    title = parts[1].strip()
    if not note_id or not title:
        raise ValueError("note requires id and title")
    note = {"id": note_id, "title": title}
    if len(parts) == 3:
        updated_at = parts[2].strip()
        if not updated_at:
            raise ValueError("updated_at must not be empty")
        note["updated_at"] = updated_at
    return note


def format_note(note: dict) -> str:
    base = f"{note['id']}|{note['title']}"
    updated_at = note.get("updated_at")
    if updated_at is None:
        return base
    if not str(updated_at).strip():
        raise ValueError("updated_at must not be empty")
    return f"{base}|{updated_at}"