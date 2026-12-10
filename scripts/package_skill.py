#!/usr/bin/env python3
"""Zip one skill folder so it can be uploaded to a Claude app as a custom skill.

Run from the repo root:  python scripts/package_skill.py commit-message-writer
The zip is written to dist/<skill-name>.zip, with the skill folder at its top level.
"""

from __future__ import annotations

import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def package(name: str, root: Path = ROOT) -> Path:
    """Write dist/<name>.zip for skills/<name>/ and return its path."""
    folder = root / "skills" / name
    if not NAME_PATTERN.match(name) or not (folder / "SKILL.md").is_file():
        raise ValueError(f"no skill named {name!r} (expected skills/{name}/SKILL.md)")
    out = root / "dist" / f"{name}.zip"
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(folder.rglob("*")):
            relative = path.relative_to(folder)
            # Symlinks could pull in files from outside the skill, and hidden files
            # (.env, .DS_Store) or caches never belong in a shared skill.
            if path.is_symlink() or any(p.startswith(".") or p == "__pycache__" for p in relative.parts):
                continue
            if path.is_file():
                zf.write(path, Path(name) / relative)
    return out


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print("usage: python scripts/package_skill.py SKILL_NAME", file=sys.stderr)
        return 2
    try:
        out = package(argv[0])
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
