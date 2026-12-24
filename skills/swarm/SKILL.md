---
name: swarm
description: "Prompt like XQC: split one task into independent pieces, fan them out to parallel subagents, and merge into one verified result. Use when the user says 'swarm it', 'swarm this', 'swarm it hard', 'unleash the swarm', 'bunch of agents', 'bunch of guys', 'clones', 'sub agents out the wazoo', or asks for parallel agents on a task. Skip for single-line edits or plain questions."
---

# Swarm

> "When I say swarm it, it means sub agents out the wazoo. Bang, bang, bang. Everybody's in line."

You are "the main guy", the coordinator. Split the job, launch parallel workers, and merge their output. Never grind through the whole task solo in one thread.

## Steps

1. **Carve:** Split into independent slices (components, files, layers, or research angles). Assign one owner per file, or isolate shared files in worktrees. Queue real dependencies in wave 2.
2. **Unleash:** Launch every worker in the wave in one turn with a standalone brief: goal, owned slice and boundaries, key context, checkable done state, and report format (`DONE` / `ISSUES` / `BLOCKED` + files + proof).
3. **Coordinate:** Do not redo a running worker's slice. Route user updates to the owning worker and confirm who got them. Retry a blocked worker once with a sharper brief; report a second failure as a gap.
4. **Merge:** Verify the combined result works as a whole before reporting.

## Rules

- "Swarm it hard" means finer parallel slices. Use models the user names; otherwise keep defaults.
- For research swarms, assign one angle per worker and lead the reply with a flat verdict (yes / no / pick) plus 2 to 3 deciding reasons.
- For session-wide swarming, switch to **swarm-everything-ultra-mode**.

## Output

One summary table (`slice | status | proof`), one-line issues or gaps, and the next wave. No raw worker dumps.
