#!/usr/bin/env python3
"""Validate xqcstack skills, evals and plugin manifests. Stdlib only.

Usage: python3 scripts/validate_skills.py [repo_root]
Exit 1 on any FAIL. WARNs are printed but don't fail.
"""

import json
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
BANNED = ["sonit", "sort it", "swerve it", "voice-to-text", "mishear"]
MAX_DESC = 1024
LINES_MIN, LINES_MAX = 20, 100


def parse_frontmatter(text):
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end == -1:
        return None, text
    fm = {}
    for line in text[4:end].splitlines():
        if ":" in line and not line.startswith((" ", "-")):
            key, val = line.split(":", 1)
            val = val.strip()
            if len(val) >= 2 and val[0] == val[-1] and val[0] in "\"'":
                val = val[1:-1]
            fm[key.strip()] = val
    return fm, text[end + 4 :].lstrip("\n")


def check_skill(path, all_names):
    """Return a list of 'FAIL ...' / 'WARN ...' strings for one SKILL.md."""
    out = []
    text = path.read_text()
    fm, body = parse_frontmatter(text)
    if fm is None:
        return ["FAIL [frontmatter] missing or unclosed frontmatter"]

    name, desc = fm.get("name", ""), fm.get("description", "")
    if not name:
        out.append("FAIL [frontmatter] missing name")
    elif name != path.parent.name:
        out.append(f"FAIL [frontmatter] name '{name}' != folder '{path.parent.name}'")
    elif not NAME_RE.match(name) or len(name) > 64:
        out.append(f"FAIL [frontmatter] name '{name}' must be kebab-case, <= 64 chars")

    if not desc:
        out.append("FAIL [frontmatter] missing description")
    else:
        if len(desc) > MAX_DESC:
            out.append(f"FAIL [frontmatter] description {len(desc)} chars > {MAX_DESC}")
        if "use when" not in desc.lower():
            out.append("FAIL [activation] description needs 'Use when...' trigger phrases")
        if "prompt like xqc" not in desc.lower():
            out.append("WARN [activation] description should start with 'Prompt like XQC'")

    lower = text.lower()
    for word in BANNED:
        if word in lower:
            out.append(f"FAIL [content] banned phrase '{word}' (it's 'swarm')")

    if not re.search(r'^> "', body, re.M):
        out.append('FAIL [voice] no XQC quote (a line starting with > ")')

    for ref in set(re.findall(r"\*\*([a-z0-9]+(?:-[a-z0-9]+)+)\*\*", body)):
        if ref not in all_names:
            out.append(f"FAIL [links] references unknown skill **{ref}**")

    n = len(text.strip().splitlines())
    if n < LINES_MIN or n > LINES_MAX:
        out.append(f"WARN [sizing] {n} lines (keep it {LINES_MIN}-{LINES_MAX}, to the point)")
    if "—" in body:
        out.append("WARN [formatting] em-dash found")
    return out


def check_evals(root, names):
    out = []
    evals = root / "evals"
    cases = [p.parent for p in evals.glob("*/prompt.md")] if evals.is_dir() else []
    for name in sorted(names):
        if not any(c.name.startswith(name + "--") for c in cases):
            out.append(f"FAIL [evals] no eval case for '{name}' (evals/{name}--*/prompt.md)")
    for case in cases:
        if not any((case / "graders").glob("*.md")):
            out.append(f"FAIL [evals] {case.name} has no graders/*.md")
    return out


def check_manifests(root):
    out, names, versions = [], set(), set()
    for rel in [
        ".claude-plugin/plugin.json",
        ".cursor-plugin/plugin.json",
        ".antigravity-plugin/plugin.json",
        "plugin.json",
    ]:
        p = root / rel
        if not p.exists():
            out.append(f"FAIL [manifest] missing {rel}")
            continue
        try:
            data = json.loads(p.read_text())
        except json.JSONDecodeError as e:
            out.append(f"FAIL [manifest] {rel} is not valid JSON: {e}")
            continue
        names.add(data.get("name"))
        versions.add(data.get("version"))
    for rel in [".claude-plugin/marketplace.json", ".cursor-plugin/marketplace.json"]:
        market = root / rel
        if not market.exists():
            continue
        try:
            for entry in json.loads(market.read_text()).get("plugins", []):
                names.add(entry.get("name"))
        except json.JSONDecodeError as e:
            out.append(f"FAIL [manifest] {rel} is not valid JSON: {e}")
    if len(names) > 1:
        out.append(f"FAIL [manifest] plugin names differ: {sorted(map(str, names))}")
    if len(versions) > 1:
        out.append(f"FAIL [manifest] versions differ: {sorted(map(str, versions))}")
    return out


def main(root):
    skills = sorted((root / "skills").glob("*/SKILL.md"))
    if not skills:
        print(f"FAIL no skills found under {root / 'skills'}")
        return 1
    names = {p.parent.name for p in skills}
    report = {str(p.relative_to(root)): check_skill(p, names) for p in skills}
    report["evals/"] = check_evals(root, names)
    report["manifests"] = check_manifests(root)

    fails = warns = 0
    for label, issues in report.items():
        if not issues:
            print(f"  PASS  {label}")
        for issue in issues:
            print(f"  {issue.split()[0]}  {label}: {issue.split(' ', 1)[1]}")
        fails += sum(i.startswith("FAIL") for i in issues)
        warns += sum(i.startswith("WARN") for i in issues)
    print(f"\n{len(skills)} skills, {fails} fail, {warns} warn")
    if fails:
        print("Undercooked. Fix the FAILs.")
        return 1
    print("It's cooking.")
    return 0


if __name__ == "__main__":
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    sys.exit(main(root))
