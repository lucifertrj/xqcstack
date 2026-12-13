# xqcstack: Prompt Your Coding Agent Like xQc with Agent Skills

<p align="center">
  <img src="assets/xqc.png" alt="xQc" width="360">
</p>

**Prompt like XQC.** Agent skills taken from xQc's vibe-coding streams, where he builds Roblox games by shouting at agent swarms. Now you can vibe code and write prompts like xQc using these Agent Skills. 

> "When I say swarm it, it means sub agents out the wazoo. Bang, bang, bang. Everybody's in line."

## Skills

| `name` | Skill | What it does | Say |
|:-------|:------|:-------------|:----|
| `swarm` | [Swarm](skills/swarm/) | Split one task into pieces, give each piece its own parallel subagent, merge into one report. | "swarm it" |
| `swarm-everything-ultra-mode` | [Ultra Mode](skills/swarm-everything-ultra-mode/) | Swarm every task for the whole session: standing teams, checkpoints, a showroom, proof every few items. | "swarm everything" |
| `super-overload` | [Super Overload](skills/super-overload/) | Max throughput: more agents, more variants, blind bakeoffs. Ramps up load so the PC doesn't blow up. | "super mega ultra cook" |
| `cook-mode` | [Cook Mode](skills/cook-mode/) | The build loop: rotify the idea, start small, bones first, revert if it sucks, don't overcook. | "let me cook" |
| `narrate-it` | [Narrate It](skills/narrate-it/) | Play-test loop: narration becomes a numbered fix list, each team gets its share, you get a fresh build. | "spawn me in" |
| `good-cop-bad-cop` | [Good Cop Bad Cop](skills/good-cop-bad-cop/) | Review loop: numbered variants, roll-call verdicts, keep and breed the hits, redo the garbage. | "absolute cinema" / "garbage" |

## Install

### Claude Code

```bash
claude plugin marketplace add lucifertrj/xqcstack
claude plugin install xqcstack@xqcstack
```

Or for one session: `claude --plugin-dir /path/to/xqcstack`. In Cursor, the plugin is defined by `.cursor-plugin/plugin.json`. Or copy `skills/*` into `~/.claude/skills/`.

### Codex

```bash
codex plugin marketplace add lucifertrj/xqcstack
```

Then install **xqcstack** from the Plugins Directory in the ChatGPT desktop app. Codex reads the plugin from `plugin.json` and the catalog from `.claude-plugin/marketplace.json`.

Skills only, no plugin:

```bash
git clone https://github.com/lucifertrj/xqcstack.git
mkdir -p ~/.agents/skills && cp -R xqcstack/skills/* ~/.agents/skills/
```

Codex picks a skill when your prompt matches it ("swarm it"). Call one by name with `$swarm`, or run `/skills` to list them.

### Antigravity

```bash
agy plugin install https://github.com/lucifertrj/xqcstack
```

The manifest is `.antigravity-plugin/plugin.json`. Skills only: copy `skills/*` into `~/.gemini/config/skills/` (all workspaces) or `.agents/skills/` (one workspace). Call a skill by name with `/swarm`.

### Grok Build

In the Agents Window, open **Customize**, choose **From GitHub Repository**, enter `lucifertrj/xqcstack`, then **Install** at project or user scope. It reads `.cursor-plugin/marketplace.json`.

Skills only:

```bash
git clone https://github.com/lucifertrj/xqcstack.git
mkdir -p ~/.agents/skills && cp -R xqcstack/skills/* ~/.agents/skills/
```

Grok Build also loads `~/.claude/skills/` and `~/.codex/skills/`, so a copy you already made for Claude Code works too. Call a skill by typing `/` in Agent chat.

## Validate and test

```bash
python3 scripts/validate_skills.py   # frontmatter, XQC quotes, links, evals, manifests
python3 -m unittest discover -s scripts   # validator tests
claude plugin validate .             # Claude Code's own plugin check
```

All three are free and run offline.

Evals run through your coding agent. `scripts/run_evals.py` sends each case in `evals/` to `claude -p` with this plugin loaded, then grades the trace with code:

```bash
python3 scripts/run_evals.py           # did the right skill fire? (~$0.20 for all 8 cases)
python3 scripts/run_evals.py --judge   # plus LLM rubric grading of the reply (~$1 per case)
```

`evals/` has one trigger case per skill (did the right skill fire, plus an LLM-graded quality check) and two negative cases, where none of these skills should fire. CI runs only the free checks on every push.

## Layout

```
skills/<name>/SKILL.md      the skills
plugin.json                 Agent Plugin manifest (Codex, Grok Build)
.claude-plugin/             Claude Code plugin + marketplace
.cursor-plugin/             Cursor / Grok Build plugin + marketplace
.antigravity-plugin/        Antigravity plugin
evals/<skill>--<case>/      claude plugin eval cases
scripts/                    validator, its tests, eval runner
notes/                      transcript notes (video IDs + quotes)
```

Sources: [notes/xqc-prompting-notes.md](notes/xqc-prompting-notes.md). "Execution is everything here."

## License

MIT, see [LICENSE](LICENSE). xqcstack is a fan project and isn't affiliated with xQc. The quotes come from his public streams.

## Acknowledgements

All the prompting in these skills comes from [xQc's YouTube channel](https://www.youtube.com/@xQcOW), mainly his "xQc Tries Vibe Coding a Roblox Game" series. Go watch him cook.
