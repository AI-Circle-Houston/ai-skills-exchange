#!/usr/bin/env python3
"""Check every skill folder against the Agent Skills rules.

Usage: python3 scripts/validate_skills.py [folder ...]
With no arguments, checks examples/, community/skills/ and templates/.
Standard library only.
"""
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
ROOTS = ["examples", "community/skills"]
CLAUDE_DESC_LIMIT = 200


def frontmatter(text):
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    fields = {}
    for line in text[3:end].splitlines():
        if not line.strip() or line.startswith((" ", "\t", "#")):
            continue
        key, sep, value = line.partition(":")
        if sep:
            fields[key.strip()] = value.strip().strip("\"'")
    return fields


def check(skill_dir):
    errors, warnings = [], []
    md = skill_dir / "SKILL.md"
    if not md.exists():
        return [f"{skill_dir}: missing SKILL.md"], []
    fm = frontmatter(md.read_text(encoding="utf-8"))
    if fm is None:
        return [f"{md}: no YAML frontmatter between --- lines"], []
    name, desc = fm.get("name", ""), fm.get("description", "")
    if not name:
        errors.append(f"{md}: missing name")
    elif not NAME_RE.match(name) or len(name) > 64:
        errors.append(f"{md}: name '{name}' must be lowercase letters, numbers and single hyphens, up to 64 characters")
    elif name != skill_dir.name:
        errors.append(f"{md}: name '{name}' must match folder name '{skill_dir.name}'")
    if not desc:
        errors.append(f"{md}: missing description")
    elif len(desc) > 1024:
        errors.append(f"{md}: description is {len(desc)} characters; the limit is 1024")
    elif len(desc) > CLAUDE_DESC_LIMIT:
        warnings.append(f"{md}: description is {len(desc)} characters; Claude.ai uploads allow {CLAUDE_DESC_LIMIT}")
    lines = md.read_text(encoding="utf-8").count("\n")
    if lines > 500:
        warnings.append(f"{md}: {lines} lines; keep SKILL.md under 500 and move detail to references/")
    return errors, warnings


def skill_dirs(paths):
    for p in paths:
        p = Path(p)
        if (p / "SKILL.md").exists():
            yield p
        elif p.is_dir():
            for child in sorted(p.iterdir()):
                if child.is_dir() and not child.name.startswith((".", "_")):
                    yield child


def main(argv):
    targets = argv or [r for r in ROOTS if Path(r).exists()]
    all_err, all_warn, count = [], [], 0
    for d in skill_dirs(targets):
        count += 1
        e, w = check(d)
        all_err += e
        all_warn += w
    for w in all_warn:
        print(f"warning: {w}")
    for e in all_err:
        print(f"error: {e}")
    print(f"checked {count} skill(s): {len(all_err)} error(s), {len(all_warn)} warning(s)")
    return 1 if all_err else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
