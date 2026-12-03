"""Thin shared-asset projector for the four PI-OAEA plugin packages.

The canonical text lives once in `shared/`. This tool copies the declared
subset into each package's `references/` and records the hashes. It does not
invent a plugin format and it does not install anything.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SHARED = REPO / "shared"
PLUGINS = REPO / "plugins"
DIST = REPO / "dist"

SHARED_BY_ROLE = {
    "requirements-and-design": [
        "engineering-contract.md", "e2e.md", "references/pi-checklist.md",
        "references/matt-methods.md", "references/risk-tailoring.md",
    ],
    "requirements-and-design-review": [
        "engineering-contract.md", "e2e.md", "references/pi-review.md",
        "references/gstack-criteria.md",
    ],
    "implementation-planning": [
        "engineering-contract.md", "e2e.md", "references/oaea-checklist.md",
        "references/vv-oracle.md", "references/risk-tailoring.md",
    ],
    "implementation-readiness-review": [
        "engineering-contract.md", "e2e.md", "references/vv-oracle.md",
        "references/gstack-criteria.md", "references/superpowers-verification.md",
    ],
}


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def project(slug: str) -> dict:
    package = PLUGINS / slug
    if not (package / ".codex-plugin" / "plugin.json").is_file():
        raise SystemExit("missing plugin.json for " + slug)
    refs = package / "references"
    refs.mkdir(exist_ok=True)
    recorded = {}
    for name in SHARED_BY_ROLE[slug]:
        source = SHARED / name
        if not source.is_file():
            raise SystemExit("missing shared asset: " + name)
        target_name = Path(name).name
        target = refs / target_name
        shutil.copyfile(source, target)
        recorded[name] = sha(source)
    (package / ".shared-manifest.json").write_text(
        json.dumps({"shared": recorded}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return recorded


def build(slug: str) -> Path:
    package = PLUGINS / slug
    target = DIST / slug
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(package, target)
    return target


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--slug", choices=sorted(SHARED_BY_ROLE))
    parser.add_argument("--build", action="store_true", help="also materialise dist/<slug>")
    args = parser.parse_args(argv)
    slugs = [args.slug] if args.slug else sorted(SHARED_BY_ROLE)
    for slug in slugs:
        recorded = project(slug)
        print(json.dumps({"package": slug, "shared": len(recorded)}, sort_keys=True))
        if args.build:
            print(json.dumps({"dist": str(build(slug))}, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())