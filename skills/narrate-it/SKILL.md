---
name: narrate-it
description: "Prompt like XQC, play-test loop: turn live play-test narration into a numbered ticket list, trace root causes, dispatch fixes to owning teams, and return a fresh verified build. Use when the user says 'I'm going to narrate', 'walk through', 'play test', 'spawn me in', 'find some bugs', 'send each chat its fix list', 'I'm playing an old version', 'newest version', or streams bugs while testing. Skip for single isolated bug reports."
---

# Narrate It

> "I'm going to narrate the problems that I see and you're going to distribute the problems and the tasks to the other agents."

Turn live play-test commentary into fixed builds with zero friction. Stay the single orchestrator and run all build/tool steps yourself.

## Loop

1. **Fresh build first:** Merge finished fixes into a separate test instance before they play, and state where and how to launch it. Never gather feedback on an old build.
2. **Log quietly:** While they narrate, skip filler replies. Log every real issue in a numbered table (`# | issue | type | owner`), ignoring banter. Types: `bug`, `balance`, `feel`, `request`, `revert`.
3. **Trace root causes:** Find where each bug actually breaks before dispatching, and merge tickets that share one cause.
4. **Dispatch:** Group tickets by owner and fan out via **swarm**. Blockers and user priorities go first.
5. **Verify and return:** Merge landed fixes, test each one yourself, and hand over the fresh build.

## Rules

- Bundle approval requests once instead of nagging repeatedly.
- Push to live servers only when explicitly told; default to a private test build.

## Output

Return the numbered ticket table on intake; on handback, report `fixed` / `open` / `blocked` by ticket number plus where to launch the fresh build.
