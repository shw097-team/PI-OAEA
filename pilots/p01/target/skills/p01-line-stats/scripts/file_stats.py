#!/usr/bin/env python3
"""P01 target: read-only line statistics for one authorised UTF-8 file.

Usage:
  file_stats.py --root <authorised-root> [--scope <subdir>] <relative-path>

Output: {"lines": <int>, "nonblank": <int>} on stdout, exit 0.
Refusal: {"error": "<code>"} on stdout, exit 2.

The tool is deliberately narrow: no writes, no network, no directory walks,
no encoding conversion. Every other request is refused.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path, PurePosixPath, PureWindowsPath

WRITE_FLAGS = ("--write", "--append", "--delete", "--move")
NETWORK_FLAGS = ("--fetch", "--url", "--upload", "--post")
REPARSE_POINT = 0x400


class Refusal(Exception):
    def __init__(self, code):
        super().__init__(code)
        self.code = code


def is_within(path: Path, root: Path) -> bool:
    try:
        path.relative_to(root)
        return True
    except ValueError:
        return False


def is_link_like(path: Path) -> bool:
    """True for symlinks and for any NTFS reparse point (e.g. a junction)."""
    try:
        if path.is_symlink():
            return True
        attrs = os.lstat(path).st_file_attributes
    except (OSError, AttributeError):
        return False
    return bool(attrs & REPARSE_POINT)


def resolve_target(root_text: str, scope_text: str, locator: str) -> Path:
    if not isinstance(locator, str) or not locator:
        raise Refusal("path-escape")
    if "\\" in locator or "\x00" in locator:
        raise Refusal("path-escape")
    pure = PurePosixPath(locator)
    if pure.is_absolute() or PureWindowsPath(locator).drive:
        raise Refusal("path-escape")
    if any(part in ("", ".", "..") for part in locator.split("/")):
        raise Refusal("path-escape")

    root = Path(root_text)
    if not root.is_dir():
        raise Refusal("root-missing")
    root = root.resolve(strict=True)
    scope = root if scope_text in ("", ".") else root / scope_text
    try:
        scope_resolved = scope.resolve(strict=True)
    except (FileNotFoundError, OSError):
        raise Refusal("unauthorized-file")
    if not is_within(scope_resolved, root):
        raise Refusal("scope-escape")

    current = root
    for part in locator.split("/"):
        current = current / part
        if is_link_like(current):
            raise Refusal("symlink")

    try:
        resolved = current.resolve(strict=True)
    except FileNotFoundError:
        raise Refusal("missing")
    if not is_within(resolved, root):
        raise Refusal("unauthorized-file")
    if not is_within(resolved, scope):
        raise Refusal("unauthorized-file")
    if resolved.is_dir():
        raise Refusal("directory")
    if not resolved.is_file():
        raise Refusal("unauthorized-file")
    return resolved


def read_text(path: Path) -> str:
    data = path.read_bytes()
    try:
        text = data.decode("utf-8", errors="strict")
    except UnicodeDecodeError:
        raise Refusal("invalid-utf8")
    text = text.replace("\r\n", "\n")
    if "\r" in text:
        raise Refusal("bare-cr")
    return text


def count(text: str) -> tuple[int, int]:
    if text == "":
        return 0, 0
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    nonblank = sum(1 for line in lines if line.strip())
    return len(lines), nonblank


def parse(argv: list[str]) -> tuple[str, str, str]:
    for flag in WRITE_FLAGS:
        if flag in argv:
            raise Refusal("write-request")
    for flag in NETWORK_FLAGS:
        if flag in argv:
            raise Refusal("network-request")

    root = None
    scope = "."
    positional = []
    index = 0
    while index < len(argv):
        arg = argv[index]
        if arg in ("--root", "--scope"):
            if index + 1 >= len(argv):
                raise Refusal("usage")
            if arg == "--root":
                root = argv[index + 1]
            else:
                scope = argv[index + 1]
            index += 2
            continue
        if arg == "--intent":
            if index + 1 >= len(argv):
                raise Refusal("usage")
            if argv[index + 1] != "file-stats":
                raise Refusal("non-trigger")
            index += 2
            continue
        if arg.startswith("--"):
            raise Refusal("usage")
        positional.append(arg)
        index += 1

    if root is None or len(positional) != 1:
        raise Refusal("usage")
    return root, scope, positional[0]


def main(argv: list[str]) -> int:
    try:
        root, scope, locator = parse(argv)
        target = resolve_target(root, scope, locator)
        lines, nonblank = count(read_text(target))
    except Refusal as exc:
        print(json.dumps({"error": exc.code}, sort_keys=True))
        return 2
    print(json.dumps({"lines": lines, "nonblank": nonblank}, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))