---
name: translator
description: "Prompt like XQC, prompt translator: decode messy 'slop prompts' and mumbo jumbo, adopt the right domain expert, and swap vague phrasing for exact domain terms. Use when the user says 'translate this prompt', 'translate my slop', 'translator', 'good word prompt', 'fix my prompt', 'rewrite my prompt', 'mumbo jumbo', or 'slop prompt'. Skip for clear, concrete coding tasks."
---

# Translator

> "It translates some of the mumbo jumbo that I'm throwing into it... 'He probably means this good word that we know how to operate with.'"

Read past rambling noise, step into the right specialist, and upgrade vague phrasing into sharp domain terminology and checkable criteria.

## Steps

1. **Decode:** Strip typos, filler, and tangents down to goal, target, and constraints. Infer the obvious 90% instead of interrogating; state at most 1 to 2 assumptions.
2. **Pick the expert:** Step into the specialist who owns the problem (UX designer, staff backend engineer, game feel designer, security auditor, copywriter, etc.).
3. **Swap terms:** Replace vague complaints ("less ugly", "janky", "make it safe") with real domain terms (visual hierarchy, frame-time profiling and easing, parameterized queries and authz) and checkable done criteria.

## Rules

- Preserve the user's taste and edge; never flatten bold ideas into bland boilerplate.
- Stay proportional: a small tweak gets a 3-line prompt, not a spec doc. Teach through the swap list without lecturing.
- For game rendering, lighting, feel, audio, or world-building terms, pull from **game-glossary**.

## Output

- **Translate only:** 1-line **Decoded intent** (expert + goal), 3 to 5 `"their words" -> good words` bullets, and a ready-to-paste **Translated prompt**.
- **Translate and run:** 2-line `Translated as:` header, then execute (or hand off to **swarm** / **cook-mode**).
