#!/usr/bin/env python3
"""Validate every skill in this repository.

Checks, in order:
  1. skills/<name>/SKILL.md exists with a parsable YAML frontmatter block.
  2. `name` equals the directory name and `description` is present.
  3. Exactly one of `triggers:` or `paths:` is declared (they are mutually exclusive).
  4. No trigger phrase is declared by two skills.
  5. No trigger phrase contains another skill's single-word trigger.
  6. No path glob is declared by two skills.
  7. Every skill name appears in README.md.

Exit code 0 when all checks pass, 1 otherwise. Run from anywhere:

    python3 scripts/validate_skills.py            # repo root is inferred
    python3 scripts/validate_skills.py --root .   # explicit root
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

try:
    import yaml
except ModuleNotFoundError:  # pragma: no cover - CI installs PyYAML
    sys.exit("PyYAML is required: python3 -m pip install pyyaml")

FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def load_skills(root: Path) -> tuple[dict[str, dict], list[str]]:
    skills: dict[str, dict] = {}
    errors: list[str] = []
    for path in sorted(root.glob("skills/*/SKILL.md")):
        name = path.parent.name
        match = FRONTMATTER.match(path.read_text(encoding="utf-8"))
        if not match:
            errors.append(f"{name}: no YAML frontmatter block")
            continue
        try:
            meta = yaml.safe_load(match.group(1)) or {}
        except yaml.YAMLError as exc:
            errors.append(f"{name}: invalid YAML ({exc.__class__.__name__})")
            continue
        if not isinstance(meta, dict):
            errors.append(f"{name}: frontmatter is not a mapping")
            continue
        if meta.get("name") != name:
            errors.append(f"{name}: name '{meta.get('name')}' does not match directory")
        if not meta.get("description"):
            errors.append(f"{name}: missing description")
        triggers = [str(t).strip().lower() for t in (meta.get("triggers") or [])]
        paths = [str(p).strip() for p in (meta.get("paths") or [])]
        if not triggers and not paths:
            errors.append(f"{name}: declares neither triggers nor paths")
        if triggers and paths:
            errors.append(f"{name}: declares both triggers and paths")
        skills[name] = {"triggers": triggers, "paths": paths}
    return skills, errors


def check_triggers(skills: dict[str, dict]) -> list[str]:
    errors: list[str] = []
    owner: dict[str, str] = {}
    for name, meta in skills.items():
        for trigger in meta["triggers"]:
            if trigger in owner and owner[trigger] != name:
                errors.append(f"trigger '{trigger}' declared by {owner[trigger]} and {name}")
            owner.setdefault(trigger, name)

    single = {t: n for t, n in owner.items() if " " not in t}
    for name, meta in skills.items():
        for trigger in meta["triggers"]:
            for word, word_owner in single.items():
                if word_owner == name:
                    continue
                if re.search(r"\b" + re.escape(word) + r"\b", trigger):
                    errors.append(
                        f"trigger '{trigger}' ({name}) contains '{word}' owned by {word_owner}"
                    )
    return errors


def check_paths(skills: dict[str, dict]) -> list[str]:
    errors: list[str] = []
    owner: dict[str, str] = {}
    for name, meta in skills.items():
        for glob in meta["paths"]:
            if glob in owner and owner[glob] != name:
                errors.append(f"path glob '{glob}' declared by {owner[glob]} and {name}")
            owner.setdefault(glob, name)
    return errors


def check_readme(root: Path, skills: dict[str, dict]) -> list[str]:
    readme_path = root / "README.md"
    if not readme_path.is_file():
        return ["README.md not found"]
    readme = readme_path.read_text(encoding="utf-8")
    return [f"{name}: not mentioned in README.md" for name in skills if name not in readme]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=None, help="repository root (default: parent of scripts/)")
    args = parser.parse_args()
    root = Path(args.root) if args.root else Path(__file__).resolve().parent.parent

    skills, errors = load_skills(root)
    if not skills:
        print("FAIL: no skills found under skills/*/SKILL.md")
        return 1
    errors += check_triggers(skills)
    errors += check_paths(skills)
    errors += check_readme(root, skills)

    triggers = sum(len(m["triggers"]) for m in skills.values())
    path_rules = sum(len(m["paths"]) for m in skills.values())
    print(f"skills: {len(skills)} | triggers: {triggers} | path globs: {path_rules}")

    if errors:
        print(f"\nFAIL: {len(errors)} problem(s)")
        for error in errors:
            print(f"  - {error}")
        return 1

    print("OK: all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
