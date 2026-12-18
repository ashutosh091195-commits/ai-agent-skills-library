#!/usr/bin/env python3
"""Validate every skill in the library against the quality bar.

Checks frontmatter, required sections, and that skills.json matches
the skills on disk (no orphans, no ghosts). Exit 0 = healthy.
No third-party dependencies; runs on any Python 3.9+.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
CATALOG = ROOT / "skills.json"
REQUIRED_FRONTMATTER = ("name", "description", "category", "version")
REQUIRED_SECTIONS = (
    "## When to Use",
    "## Workflow",
    "## Output Format",
    "## Guardrails",
    "## Example",
)


def parse_frontmatter(text):
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    fields = {}
    for line in text[3:end].strip().splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    return fields


def validate_skill(path, errors):
    text = path.read_text(encoding="utf-8")
    skill_id = path.parent.name
    category = path.parent.parent.name
    label = f"skills/{category}/{skill_id}"
    frontmatter = parse_frontmatter(text)
    if frontmatter is None:
        errors.append(f"{label}: missing YAML frontmatter")
        return
    for field in REQUIRED_FRONTMATTER:
        if not frontmatter.get(field):
            errors.append(f"{label}: frontmatter missing '{field}'")
    if frontmatter.get("name") != skill_id:
        errors.append(f"{label}: name does not match folder '{skill_id}'")
    if frontmatter.get("category") != category:
        errors.append(f"{label}: category does not match folder '{category}'")
    for section in REQUIRED_SECTIONS:
        if section not in text:
            errors.append(f"{label}: missing required section '{section}'")


def main():
    errors = []
    skill_files = sorted(SKILLS_DIR.glob("*/*/SKILL.md"))
    if not skill_files:
        errors.append("no skills found under skills/<category>/<skill>/SKILL.md")
    for path in skill_files:
        validate_skill(path, errors)
    on_disk = {p.relative_to(ROOT).as_posix() for p in skill_files}
    try:
        catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"skills.json: cannot parse ({exc})")
        catalog = {"skills": []}
    in_catalog = set()
    seen_ids = set()
    for entry in catalog.get("skills", []):
        entry_id = entry.get("id", "<missing id>")
        if entry_id in seen_ids:
            errors.append(f"skills.json: duplicate id '{entry_id}'")
        seen_ids.add(entry_id)
        path = entry.get("path", "")
        in_catalog.add(path)
        if not (ROOT / path).is_file():
            errors.append(f"skills.json: '{entry_id}' path missing: {path}")
    for orphan in sorted(on_disk - in_catalog):
        errors.append(f"{orphan}: on disk but missing from skills.json")
    if errors:
        print(f"FAILED: {len(errors)} problem(s) found")
        for error in errors:
            print(f"  - {error}")
        return 1
    print(f"OK: {len(skill_files)} skill(s) validated, catalog in sync.")
    for path in skill_files:
        print(f"  - {path.parent.parent.name}/{path.parent.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
