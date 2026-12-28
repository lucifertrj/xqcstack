# xqcstack: Prompt Your Coding Agent Like xQc with Agent Skills

<p align="center">
  <img src="assets/xqc-captioned.gif" alt="xQc saying Be quiet. Be quiet. Let Claude cook." width="360">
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
| `translator` | [Translator](skills/translator/) | Prompt translator: decode messy slop prompts, step into the right domain expert, and swap mumbo jumbo for the good words. | "translate my slop" |
| `aura-check` | [Aura Check](skills/aura-check/) | Presence audit: flag technically clean but flat output, kill generic defaults, and upgrade moments with concrete framing, pacing, and punch. | "aura check" / "no aura" |
| `game-glossary` | [Game Glossary](skills/game-glossary/) | Game dev subject expert: clustered rendering, lighting, materials, worlds, feel, audio, and performance reference for prompting and building new games. | "game glossary" / "rendering stack" |

## Install

### Claude Code

```bash
/plugin marketplace add lucifertrj/xqcstack
/plugin install xqcstack@xqcstack
```

From a terminal, the same thing is `claude plugin marketplace add lucifertrj/xqcstack` then `claude plugin install xqcstack@xqcstack`. To update later: `claude plugin update xqcstack`.

### Codex

```bash
codex plugin marketplace add lucifertrj/xqcstack
codex plugin add xqcstack@xqcstack
```

To update later:

```bash
codex plugin marketplace upgrade xqcstack
codex plugin add xqcstack@xqcstack
```

You can also install **xqcstack** from the Plugins Directory in the ChatGPT desktop app.

### Antigravity

```bash
agy plugin install https://github.com/lucifertrj/xqcstack
```

### Grok Build

In the Agents Window, open **Customize**, choose **From GitHub Repository**, enter `lucifertrj/xqcstack`, then **Install** at project or user scope.

### Any other agent

One command with the [`skills`](https://github.com/vercel-labs/skills) CLI. It works with Cursor, Codex, Copilot, Gemini CLI, opencode and more. Add `-g` to install globally.

```bash
npx skills add https://github.com/lucifertrj/xqcstack            # all nine skills
npx skills add https://github.com/lucifertrj/xqcstack --skill swarm   # just one
```

<details>
<summary>No installer? Copy the skills yourself</summary>

```bash
git clone https://github.com/lucifertrj/xqcstack.git
mkdir -p ~/.claude/skills && cp -R xqcstack/skills/* ~/.claude/skills/
```

Then restart your agent. Swap `~/.claude/skills/` for your agent's skills folder from the table below. For one Claude Code session without installing, run `claude --plugin-dir /path/to/xqcstack`.

</details>

### Also works with

Each agent reads the plugin manifest or skills folder below.

| Agent | Plugin manifest | Skills folder (copy `skills/*` here) |
|:------|:----------------|:--------------------------------------|
| Claude Code | `.claude-plugin/plugin.json` | `~/.claude/skills/` or `.claude/skills/` |
| Codex | `plugin.json` + `.claude-plugin/marketplace.json` | `~/.agents/skills/` or `.agents/skills/` |
| Cursor | `.cursor-plugin/plugin.json` | via `npx skills add` |
| Antigravity | `.antigravity-plugin/plugin.json` | `~/.gemini/config/skills/` (all workspaces) or `.agents/skills/` (one workspace) |
| Grok Build | `.cursor-plugin/marketplace.json` | `~/.agents/skills/`, and it also loads `~/.claude/skills/` and `~/.codex/skills/` |

## Use it

Just talk like xQc. Each skill fires when your prompt matches its trigger:

```text
swarm it: add a leaderboard, a shop and a daily reward
```

```text
let me cook. new idea: a tycoon game where you run a lemonade stand
```

Or call a skill by name:

| Agent | How to call a skill |
|:------|:--------------------|
| Claude Code | `/xqcstack:swarm` as a plugin, `/swarm` if you copied the skills |
| Codex | `$swarm`, or `/skills` to list them |
| Antigravity | `/swarm` |
| Grok Build | type `/` in Agent chat |

## Validate and test

```bash
python3 scripts/validate_skills.py   # frontmatter, XQC quotes, links, evals, manifests
python3 -m unittest discover -s scripts   # validator tests
claude plugin validate .             # Claude Code's own plugin check
```

All three are free and run offline.

Evals run through your coding agent. `scripts/run_evals.py` sends each case in `evals/` to `claude -p` with this plugin loaded, then grades the trace with code:

```bash
python3 scripts/run_evals.py           # did the right skill fire? (~$0.20 for all 11 cases)
python3 scripts/run_evals.py --judge   # plus LLM rubric grading of the reply (~$1 per case)
```

`evals/` has one trigger case per skill (did the right skill fire, plus an LLM-graded quality check) and two negative cases, where none of these skills should fire. CI runs only the free checks on every push.

## License

MIT, see [LICENSE](LICENSE). xqcstack is a fan project and isn't affiliated with xQc. The quotes come from his public streams.

## Acknowledgements

All the prompting in these skills comes from [xQc's YouTube channel](https://www.youtube.com/@xQcOW), mainly his "xQc Tries Vibe Coding a Roblox Game" series. Go watch him cook.