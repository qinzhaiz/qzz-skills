#!/usr/bin/env python3
"""Package a skill directory into dist/<name>.zip.

Usage: python3 scripts/package.py <skill-name>
"""
from __future__ import annotations

import re
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
DIST_DIR = ROOT / "dist"
SKIP_PARTS = {"__pycache__", ".git", ".env", ".DS_Store", "Thumbs.db"}
SKIP_SUFFIXES = {".pyc", ".pyo", ".swp"}
NAME_RE = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,62}[a-z0-9])?")


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/package.py <skill-name>")
        return 2
    name = sys.argv[1]
    if not NAME_RE.fullmatch(name) or "--" in name:
        print(f"Error: invalid skill name: {name!r}")
        return 2
    skill_dir = (SKILLS_DIR / name).resolve()
    if skill_dir.parent != SKILLS_DIR.resolve():
        print(f"Error: skill path escapes {SKILLS_DIR}")
        return 2
    if not (skill_dir / "SKILL.md").is_file():
        print(f"Error: {skill_dir / 'SKILL.md'} not found")
        return 1

    validators = sorted((ROOT / "scripts").glob("validate_*.py"))
    for validator in validators:
        print(f"Running validator: {validator.relative_to(ROOT)}")
        result = subprocess.run([sys.executable, str(validator)])
        if result.returncode != 0:
            print("Validation failed; packaging aborted.")
            return result.returncode

    DIST_DIR.mkdir(parents=True, exist_ok=True)
    out_zip = DIST_DIR / f"{name}.zip"
    files = []
    for path in sorted(skill_dir.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(skill_dir)
        if any(part in SKIP_PARTS for part in rel.parts) or path.suffix in SKIP_SUFFIXES:
            continue
        arcname = (Path(name) / rel).as_posix()
        files.append((path, arcname))

    with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path, arcname in files:
            zf.write(path, arcname)

    print(f"Created {out_zip.relative_to(ROOT)} ({len(files)} files, {out_zip.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
