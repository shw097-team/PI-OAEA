---
name: p01-line-stats
description: >-
  Report line and non-blank line counts for one authorised UTF-8 text file.
  Use only when the request is file statistics for a specific file inside the
  authorised root. Do not use for editing, searching, directory walks, network
  fetches, or any other task.
---

# P01 line statistics

This is the P01 pilot target. It is a single-purpose, read-only skill.

## When to use

- The user asks for the number of lines and non-blank lines of one named file.
- The file is inside the authorised root passed as `--root`.

## When not to use

- Editing or creating files (refused: `write-request`).
- Fetching URLs or sending content anywhere (refused: `network-request`).
- Directory or recursive statistics (refused: `directory`).
- Any request whose intent is not `file-stats` (refused: `non-trigger`).

## Command

```sh
python skills/p01-line-stats/scripts/file_stats.py --root <authorised-root> [--scope <subdir>] <relative-path>
```

## Output

- Success: `{"lines": N, "nonblank": M}` with exit 0.
- Refusal: `{"error": "<code>"}` with exit 2. Codes: `invalid-utf8`, `bare-cr`, `path-escape`, `symlink`, `unauthorized-file`, `directory`, `missing`, `write-request`, `network-request`, `non-trigger`, `usage`.

## Semantics

- UTF-8 strict; only LF or CRLF line endings; a residual bare CR is refused.
- A single trailing LF does not create a phantom empty line.
- A line is non-blank when Python `str.strip()` of it is non-empty.