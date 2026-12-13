#!/usr/bin/env python3
"""Unit tests for validate_skills.py. Run: python3 -m unittest discover scripts"""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import validate_skills as v  # noqa: E402

GOOD = """---
name: {name}
description: "Prompt like XQC: fan out agents. Use whenever the user says 'swarm it'."
---

# Title

> "Swarm it. Swarm it. Swarm it."

""" + "\n".join(f"- line {i}" for i in range(25)) + "\n"


def make_repo(tmp, skills=None, evals=True, version_b="0.1.0"):
    root = Path(tmp)
    for name, body in (skills or {"swarm": None}).items():
        d = root / "skills" / name
        d.mkdir(parents=True)
        (d / "SKILL.md").write_text(body if body is not None else GOOD.format(name=name))
        if evals:
            case = root / "evals" / f"{name}--triggers"
            (case / "graders").mkdir(parents=True)
            (case / "prompt.md").write_text("swarm it")
            (case / "graders" / "skill.md").write_text("---\ntype: llm\n---\nok")
    for rel, ver in [
        (".claude-plugin/plugin.json", "0.1.0"),
        (".cursor-plugin/plugin.json", version_b),
        (".antigravity-plugin/plugin.json", "0.1.0"),
        ("plugin.json", "0.1.0"),
    ]:
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps({"name": "xqcstack", "version": ver}))
    return root


def fails(issues):
    return [i for i in issues if i.startswith("FAIL")]


class SkillChecks(unittest.TestCase):
    def check(self, body, name="swarm", names=("swarm",)):
        with tempfile.TemporaryDirectory() as tmp:
            root = make_repo(tmp, {name: body})
            return v.check_skill(root / "skills" / name / "SKILL.md", set(names))

    def test_good_skill_passes(self):
        self.assertEqual(self.check(GOOD.format(name="swarm")), [])

    def test_missing_frontmatter(self):
        self.assertIn("missing or unclosed", self.check("# no frontmatter")[0])

    def test_name_must_match_folder(self):
        out = self.check(GOOD.format(name="other"))
        self.assertTrue(any("!= folder" in i for i in fails(out)))

    def test_description_needs_trigger_phrase(self):
        body = GOOD.format(name="swarm").replace("Use whenever", "Triggers on")
        self.assertTrue(any("Use when" in i for i in fails(self.check(body))))

    def test_banned_mishearing_fails(self):
        body = GOOD.format(name="swarm") + "\nSay Sonit.\n"
        self.assertTrue(any("banned phrase" in i for i in fails(self.check(body))))

    def test_needs_xqc_quote(self):
        body = GOOD.format(name="swarm").replace('> "Swarm it. Swarm it. Swarm it."', "")
        self.assertTrue(any("XQC quote" in i for i in fails(self.check(body))))

    def test_unknown_skill_reference_fails(self):
        body = GOOD.format(name="swarm") + "\nSee **ship-it-now**.\n"
        self.assertTrue(any("unknown skill" in i for i in fails(self.check(body))))

    def test_known_skill_reference_passes(self):
        body = GOOD.format(name="swarm") + "\nSee **cook-mode**.\n"
        self.assertEqual(fails(self.check(body, names=("swarm", "cook-mode"))), [])

    def test_long_skill_warns(self):
        body = GOOD.format(name="swarm") + "x\n" * 120
        out = self.check(body)
        self.assertEqual(fails(out), [])
        self.assertTrue(any("[sizing]" in i for i in out))


class RepoChecks(unittest.TestCase):
    def test_full_repo_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(v.main(make_repo(tmp)), 0)

    def test_missing_eval_case_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = make_repo(tmp, evals=False)
            self.assertTrue(any("no eval case" in i for i in v.check_evals(root, {"swarm"})))

    def test_manifest_version_mismatch_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = make_repo(tmp, version_b="9.9.9")
            self.assertTrue(any("versions differ" in i for i in v.check_manifests(root)))


if __name__ == "__main__":
    unittest.main()
