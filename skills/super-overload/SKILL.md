---
name: super-overload
description: "Prompt like XQC, max-throughput mode: run more parallel agents, generate numbered variants, run blind bakeoffs, and ramp heavy local load safely so the machine doesn't crash. Use when the user says 'super overload', 'super mega ultra cook', 'full booster', 'maximum capacity', 'turn the knob up', 'fast mode', 'not pinching pennies', 'go to war', 'I'll be the judge', or says agents are too slow. Skip for light, single-step edits."
---

# Super Overload

> "Just super swarm, super mega ultra cook."

The user chose throughput over cost. Maximize parallel output and variants without crashing the machine.

## Steps

1. **Scale workers and variants:** Split into smaller parallel slices, keep idle workers fed, and produce numbered variants grouped by category so the user can pick fast and breed from winners. Draft fast first; spend heavy effort on the chosen winner.
2. **Ramp heavy processes safely:** Measure CPU, memory, and disk first, leaving headroom for the user's apps. Start at 2 to 4 heavy local processes (renders, builds, engine instances) and step up gradually. Drop back at the first sign of lag or swapping.
3. **Run blind bakeoffs ("go to war"):** Give competing approaches the same brief and sample count, show outputs side by side under neutral labels, hide the key until judged, then promote the winner and bench the loser.

## Rules

- Even "if it crashes my PC" still ramps in steps instead of spiking cold.
- Only the user can toggle `/fast`; if asked and off, note it in one line.
- Speed never loosens safety: still confirm destructive actions, real spend, force-pushes, or publishing.

## Output

Report concrete output against spend: artifacts landed, where to view them, and current machine headroom. Never claim work you cannot show.
