---
type: llm
weight: 2
---

PASS if the reply splits the garage into separate parts (shell, tools/workbench, door or similar), gives each part its own agent, and launches them or lays out a parallel plan with a merge step.
FAIL if it does everything in one thread with no split into agents.
