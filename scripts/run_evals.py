#!/usr/bin/env python3
"""Run evals/ through a coding agent (`claude -p`) and grade the traces with code.

Default: trigger check only. Each case runs with this plugin loaded and stops as soon
as a skill fires, so a run costs seconds of plan usage. No judge model.
  --judge  also runs each case to the end and grades graders/*.md `type: llm`
           rubrics with a second `claude -p` call (costs more).

Usage:
  python3 scripts/run_evals.py                 # all cases, trigger check
  python3 scripts/run_evals.py --case 'swarm*' # filter by glob
  python3 scripts/run_evals.py --judge -j 4    # full runs + rubric grading
"""

import argparse
import fnmatch
import json
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from validate_skills import parse_frontmatter  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
BLOCKED = "Bash,Write,Edit,NotebookEdit,WebFetch,WebSearch"


def load_case(case_dir):
    fm, prompt = parse_frontmatter((case_dir / "prompt.md").read_text())
    graders = []
    for g in sorted((case_dir / "graders").glob("*.md")):
        gfm, body = parse_frontmatter(g.read_text())
        gfm["name"], gfm["rubric"] = g.stem, body.strip()
        graders.append(gfm)
    tools = (fm or {}).get("allowed_tools", "[]").strip("[]").replace(" ", "")
    return {
        "name": case_dir.name,
        "prompt": prompt.strip(),
        "max_turns": int((fm or {}).get("max_turns", 8)),
        "tools": tools or "Skill",
        "graders": graders,
    }


def is_negative(case):
    return any(g.get("type") == "tool_used" and g.get("max") == "0" for g in case["graders"])


def run_agent(case, full, model):
    """Run claude -p in an empty temp dir, return (tool_uses, last_text, cost)."""
    turns = case["max_turns"] if full else min(case["max_turns"], 3)
    cmd = ["claude", "-p", "--plugin-dir", str(ROOT), "--output-format", "stream-json",
           "--verbose", "--max-turns", str(turns), "--allowedTools", case["tools"],
           "--disallowedTools", BLOCKED]
    if model:
        cmd += ["--model", model]
    cmd += ["--", case["prompt"]]
    stop_early = not full and not is_negative(case)
    tool_uses, last_text, cost = [], "", None
    with tempfile.TemporaryDirectory() as cwd:
        proc = subprocess.Popen(cmd, cwd=cwd, stdin=subprocess.DEVNULL,
                                stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
        try:
            for line in proc.stdout:
                try:
                    event = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if event.get("type") == "assistant":
                    for block in event["message"].get("content", []):
                        if block.get("type") == "tool_use":
                            tool_uses.append((block["name"], json.dumps(block["input"])))
                        elif block.get("type") == "text":
                            last_text = block["text"]
                    if stop_early and any(n == "Skill" for n, _ in tool_uses):
                        break
                elif event.get("type") == "result":
                    cost = event.get("total_cost_usd")
                    last_text = event.get("result") or last_text
        finally:
            proc.kill()
            proc.wait()
    return tool_uses, last_text, cost


def grade_tool_used(g, tool_uses):
    pattern = re.compile(g.get("input_match", ".*"))
    hits = sum(1 for name, inp in tool_uses if name == g.get("tool") and pattern.search(inp))
    lo, hi = int(g.get("min", 1)), g.get("max")
    ok = hits >= lo and (hi is None or hits <= int(hi))
    return ok, f"{hits} matching {g.get('tool')} call(s)"


def grade_llm(g, reply, model):
    ask = (f"Grade this reply against the rubric. Answer with exactly PASS or FAIL on the "
           f"first line, then one short reason.\n\nRUBRIC:\n{g['rubric']}\n\nREPLY:\n{reply}")
    cmd = ["claude", "-p", "--max-turns", "1", "--disallowedTools", BLOCKED + ",Skill,Agent"]
    if model:
        cmd += ["--model", model]
    out = subprocess.run(cmd + ["--", ask], capture_output=True, text=True,
                         stdin=subprocess.DEVNULL, timeout=300).stdout.strip()
    return out.upper().startswith("PASS"), (out.splitlines() or ["no answer"])[0][:80]


def run_case(case, judge, model):
    tool_uses, reply, cost = run_agent(case, judge, model)
    results = []
    for g in case["graders"]:
        if g.get("type") == "tool_used":
            results.append((g["name"], *grade_tool_used(g, tool_uses)))
        elif g.get("type") == "llm" and judge:
            results.append((g["name"], *grade_llm(g, reply, model)))
    fired = sorted({json.loads(i).get("skill", "?") for n, i in tool_uses if n == "Skill"})
    return case["name"], results, fired, cost


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--case", default="*", help="glob over case folder names")
    ap.add_argument("--judge", action="store_true", help="full runs + LLM rubric grading")
    ap.add_argument("-j", "--jobs", type=int, default=2, help="cases in parallel (default 2)")
    ap.add_argument("--model", help="model for the agent and judge")
    args = ap.parse_args()

    if not shutil.which("claude"):
        print("claude CLI not found. Install Claude Code first.")
        return 2
    cases = [load_case(p.parent) for p in sorted((ROOT / "evals").glob("*/prompt.md"))
             if fnmatch.fnmatch(p.parent.name, args.case)]
    if not cases:
        print(f"no cases match {args.case!r}")
        return 2

    mode = "trigger + judge" if args.judge else "trigger only"
    print(f"Swarming {len(cases)} cases ({mode}, {args.jobs} at a time)...\n")
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        outcomes = list(pool.map(lambda c: run_case(c, args.judge, args.model), cases))

    failed, total_cost = 0, 0.0
    for name, results, fired, cost in outcomes:
        ok = all(r[1] for r in results)
        failed += not ok
        total_cost += cost or 0
        print(f"{'PASS' if ok else 'FAIL'}  {name}  fired: {', '.join(fired) or 'none'}")
        for grader, passed, detail in results:
            print(f"        {'ok ' if passed else 'XX '} {grader}: {detail}")
    print(f"\n{len(cases) - failed}/{len(cases)} cases passed"
          + (f", reported cost ${total_cost:.2f}" if total_cost else ""))
    print("Absolute cinema." if not failed else "You fell off. Check the XX lines.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
