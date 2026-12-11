#!/usr/bin/env python3
"""Package skill folders as ZIPs that Claude, ChatGPT and others accept.

The ZIP contains the folder itself (my-skill/SKILL.md), which is what
Claude.ai expects. Output is reproducible: fixed timestamps, sorted entries.

Usage:
  python3 scripts/package_skill.py path/to/skill [more/skills ...]
  python3 scripts/package_skill.py --all        # every skill in examples/ and community/skills/
"""
import sys
import zipfile
from pathlib import Path

OUT = Path("downloads")
FIXED = (2026, 1, 1, 0, 0, 0)


def package(skill_dir: Path) -> Path:
    if not (skill_dir / "SKILL.md").exists():
        raise SystemExit(f"{skill_dir} has no SKILL.md")
    OUT.mkdir(exist_ok=True)
    dest = OUT / f"{skill_dir.name}.zip"
    files = sorted(p for p in skill_dir.rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.name != ".DS_Store")
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            arc = Path(skill_dir.name) / f.relative_to(skill_dir)
            info = zipfile.ZipInfo(arc.as_posix(), FIXED)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (0o755 if f.stat().st_mode & 0o111 else 0o644) << 16
            z.writestr(info, f.read_bytes())
    return dest


def all_skills():
    for root in ("examples", "community/skills"):
        r = Path(root)
        if r.exists():
            for d in sorted(r.iterdir()):
                if (d / "SKILL.md").exists():
                    yield d


def main(argv):
    if not argv:
        raise SystemExit(__doc__)
    dirs = list(all_skills()) if argv == ["--all"] else [Path(a) for a in argv]
    for d in dirs:
        print(package(d))


if __name__ == "__main__":
    main(sys.argv[1:])
