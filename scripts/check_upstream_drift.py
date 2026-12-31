#!/usr/bin/env python3
"""Compare local skill bodies with the upstreams recorded in scripts/upstreams.json.

Two questions per upstream skill:

  local divergence  the local body differs from upstream at the recorded commit
                    (after the documented mechanical edits are reversed)
  upstream drift    upstream HEAD differs from the recorded commit

Usage:

    python3 scripts/check_upstream_drift.py                       # human summary
    python3 scripts/check_upstream_drift.py --json-out drift.json --markdown-out drift.md
    python3 scripts/check_upstream_drift.py --fail-on-drift       # exit 1 when anything moved

Exit codes: 0 clean or drift reported without --fail-on-drift, 1 drift with
--fail-on-drift, 2 setup or network error.

Requires git and network access. No third-party Python packages.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

FRONTMATTER = re.compile(r"\A---\n.*?\n---\n", re.S)


def body(text: str) -> str:
    return FRONTMATTER.sub("", text, count=1)


def git(repo: Path, *args: str) -> str:
    result = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed in {repo}: {result.stderr.strip()}")
    return result.stdout


def clone(url: str, dest: Path) -> None:
    subprocess.run(
        ["git", "clone", "--quiet", "--filter=blob:none", "--no-checkout", url, str(dest)],
        check=True, capture_output=True, text=True,
    )


def resolve(repo: Path, rev: str) -> str:
    for candidate in (rev, f"origin/{rev}"):
        try:
            return git(repo, "rev-parse", "--verify", f"{candidate}^{{commit}}").strip()
        except RuntimeError:
            continue
    raise RuntimeError(f"{rev} not found in {repo}")


def head_of(repo: Path) -> str:
    try:
        return git(repo, "rev-parse", "--verify", "origin/HEAD^{commit}").strip()
    except RuntimeError:
        return git(repo, "rev-parse", "--verify", "HEAD^{commit}").strip()


def show(repo: Path, rev: str, path: str) -> str:
    return git(repo, "show", f"{rev}:{path}")


def restore_local_edits(text: str, crossref: dict[str, str]) -> str:
    for local_name, upstream_ref in crossref.items():
        text = text.replace(f"`{local_name}`", f"`{upstream_ref}`")
    return text


def apply_upstream_edits(text: str, edits: list[list[str]]) -> str:
    for old, new in edits:
        text = text.replace(old, new)
    return text


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=None, help="repository root (default: parent of scripts/)")
    parser.add_argument("--json-out", default=None, help="write the machine-readable report here")
    parser.add_argument("--markdown-out", default=None, help="write a markdown report here")
    parser.add_argument("--fail-on-drift", action="store_true", help="exit 1 when drift is found")
    args = parser.parse_args()

    root = Path(args.root) if args.root else Path(__file__).resolve().parent.parent
    manifest = json.loads((root / "scripts" / "upstreams.json").read_text())

    local_skills = {p.parent.name: p for p in root.glob("skills/*/SKILL.md")}
    drift: list[dict] = []
    divergence: list[dict] = []
    errors: list[str] = []

    workdir = Path(tempfile.mkdtemp(prefix="upstream-drift-"))
    try:
        for upstream in manifest["upstreams"]:
            name = upstream["name"]
            repo_dir = workdir / re.sub(r"[^a-z0-9]+", "-", name.lower())
            try:
                clone(upstream["url"], repo_dir)
                recorded = resolve(repo_dir, upstream["recorded_commit"])
                head = head_of(repo_dir)
            except (RuntimeError, subprocess.CalledProcessError) as exc:
                errors.append(f"{name}: {exc}")
                continue

            crossref = upstream.get("crossref_map", {})
            body_edits = upstream.get("body_edits", {})
            for skill in upstream["skills"]:
                if skill not in local_skills:
                    errors.append(f"{name}: lists '{skill}' but skills/{skill}/SKILL.md is missing")
                    continue
                path = f"{upstream['skill_root']}/{skill}/SKILL.md"
                try:
                    at_recorded = body(show(repo_dir, recorded, path))
                    at_head = body(show(repo_dir, head, path))
                except RuntimeError as exc:
                    errors.append(f"{name}/{skill}: {exc}")
                    continue

                expected_local = apply_upstream_edits(at_recorded, body_edits.get(skill, []))
                actual_local = body(local_skills[skill].read_text())
                if restore_local_edits(actual_local, crossref) != expected_local:
                    divergence.append({"upstream": name, "skill": skill})

                if at_head != at_recorded:
                    added = len(at_head.splitlines()) - len(at_recorded.splitlines())
                    drift.append({
                        "upstream": name, "skill": skill, "recorded_commit": recorded,
                        "head_commit": head, "line_delta": added,
                    })

            print(f"{name}: {len(upstream['skills'])} skills, recorded {recorded[:8]}, head {head[:8]}"
                  + ("" if recorded == head else "  <- upstream moved"))
    finally:
        shutil.rmtree(workdir, ignore_errors=True)

    unaccounted = sorted(set(local_skills) - set(manifest.get("written_here", []))
                         - {s for u in manifest["upstreams"] for s in u["skills"]})
    if unaccounted:
        errors.append(f"skills not listed in scripts/upstreams.json: {', '.join(unaccounted)}")

    report = {
        "upstreams": [u["name"] for u in manifest["upstreams"]],
        "skills_checked": sum(len(u["skills"]) for u in manifest["upstreams"]),
        "drift": drift,
        "local_divergence": divergence,
        "errors": errors,
    }

    print()
    if errors:
        print(f"ERRORS ({len(errors)})")
        for error in errors:
            print(f"  - {error}")
    print(f"local divergence: {len(divergence)}")
    for item in divergence:
        print(f"  - {item['skill']} ({item['upstream']})")
    print(f"upstream drift: {len(drift)}")
    for item in drift:
        print(f"  - {item['skill']} ({item['upstream']}) {item['line_delta']:+d} lines")

    if args.json_out:
        Path(args.json_out).write_text(json.dumps(report, indent=2) + "\n")
    if args.markdown_out:
        lines = ["# Upstream drift", ""]
        lines.append(f"Checked {report['skills_checked']} imported skills against "
                     f"{len(report['upstreams'])} upstreams.")
        lines.append("")
        if errors:
            lines.append("## Errors")
            lines.append("")
            lines += [f"- {e}" for e in errors]
            lines.append("")
        if divergence:
            lines.append("## Local bodies that differ from their recorded commit")
            lines.append("")
            lines += [f"- `{i['skill']}` ({i['upstream']})" for i in divergence]
            lines.append("")
        if drift:
            lines.append("## Skills with newer upstream content")
            lines.append("")
            lines.append("| Skill | Upstream | Line delta |")
            lines.append("| --- | --- | --- |")
            lines += [f"| `{i['skill']}` | {i['upstream']} | {i['line_delta']:+d} |" for i in drift]
            lines.append("")
            lines.append("Re-sync one set per pull request, keep the local `triggers:` block, "
                         "and copy any `references/` file the SKILL.md links to.")
        if not drift and not divergence and not errors:
            lines.append("Every imported skill matches its recorded commit, and no upstream moved.")
        Path(args.markdown_out).write_text("\n".join(lines) + "\n")

    if errors:
        return 2
    if (drift or divergence) and args.fail_on_drift:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
