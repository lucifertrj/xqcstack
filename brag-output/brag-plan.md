# Brag Plan: xqcstack

## What is this app?
xqcstack is a plugin of 6 Agent Skills that let you prompt your coding agent the way xQc does on his vibe-coding streams ("swarm it", "let me cook", "absolute cinema"), so you can build games by shouting at agent swarms.

## The angle
A Twitch-stream meme drop. Pop-up "stream windows" of xQc slam onto the screen with typewriter captions as if chat is watching history happen: **xQc is swarming coding agents to build a game.** Then the reveal: you can do it too. Six skills, each one a phrase you type.

## Hook (first 2-3 seconds)
A purple stream window pops open over a dark stream overlay with fake chat scrolling. It's xQc mid-stream. A typewriter caption types: "BREAKING: xQc is swarming coding agents to build a game."

## Key moments
- Pop-up #2: the stare. Typewriter: `"My job is to write slop prompts."` (verbatim from skills/cook-mode).
- Reveal slam: **xqcstack**. "6 Agent Skills. Prompt like xQc." (README).
- The six skills land one by one on a 3x2 grid. Each card shows the trigger phrase typed into a prompt bar plus the skill name.

## Outro / punchline
The repo's own "Be quiet. Be quiet." image pops up with an error buzz. Then the install command types out. A small "fan project · not affiliated with xQc" line (from the README license note).

## User flow worth showing
Type a trigger phrase into your agent's prompt, and the matching skill fires. Each card shows `> swarm it` turning into the `swarm` skill.

## Tone
- Preset: chaotic
- Creative direction: Twitch-stream meme drop / clip-channel energy
- Interpretation: hard cuts, pop-up windows that punch in, typewriter captions, chat spam. But every line holds long enough to read.

## Format: landscape, 1920x1080
## Duration: 25s

## Visual identity
The repo has no CSS, so the visuals are stream-native:
- Background: #0e0e10 (stream dark)
- Accent: #9146ff (stream purple), secondary #00f593 (hype green)
- Text: #efeff1
- Display font: Archivo Black. Mono: JetBrains Mono. Body: Inter
- Strongest visual element: xQc stream frames (user-supplied) + `assets/xqc.png` from the repo

## Share copy (draft)
xQc vibe-codes Roblox games by yelling "swarm it" at agent swarms. Now your coding agent speaks xQc too: 6 Agent Skills. github.com/lucifertrj/xqcstack

## Audio direction
- Role: dense rhythmic layer under narration
- Music: happy-beats-business-moves-vol-1 (bundled), ducked to about 0.14 under the voiceover, swelling up at the end
- Music cue guidance: preset read, 120.19 BPM, beats on x.02 / x.52. Strong cues used: 8.02 (reveal, on grid), 21.01 (be quiet), 23.02 (outro). Cards snap every 3rd beat: 12.02, 13.52, 15.02, 16.52, 18.02, 19.52 (1.5s apart, so each stays readable).
- Audio-reactive: none (the voice carries the energy; hard cuts instead)
- SFX: keypress ticks on typewriters, drop on pop-ups, bong on the reveal slam, card-place on cards, error buzz on "be quiet"
- Restraint rule: SFX never over the voice's words at full level. Keys stay quiet.

## Voiceover script (Kokoro am_puck, speed 1.1)
- 0.3 "Breaking news. xQc is swarming coding agents to build a game."
- 5.1 "He doesn't write code. He writes slop prompts."
- 8.1 "Now you can too. xqcstack. Six agent skills."
- 12.1 / 13.6 / 15.1 / 16.6 / 18.1 / 19.6: "Swarm it." "Swarm everything." "Super mega ultra cook." "Let me cook." "Spawn me in." "Absolute cinema."
- 21.1 "Be quiet. Be quiet."
- 23.1 "Install it. Start swarming."

## Storyboard

### Scene 1: Breaking stream (0.0–4.9s)
Stream overlay: LIVE badge, fake chat column spamming "SWARM IT", "W", "KEKW". The stream window (xqc-stream.jpg) pops in with a punch-zoom. A lower-third types "BREAKING: xQc is swarming coding agents to build a game." and holds about 2s.
Sequential: chat lines scroll, typewriter. Audio: drop on pop, key ticks. Transition: hard cut.

### Scene 2: Slop prompts (4.9–8.0s)
A second window (xqc-stare.jpg) pops in at an angle over the first. Typewriter: `"My job is to write slop prompts."` holds about 1.5s.
Transition: flash cut.

### Scene 3: Reveal (8.0–11.6s)
Black. **xqcstack** slams in at 8.02 (beat-locked) with a bong. Subline: "6 Agent Skills. Prompt like xQc."
Transition: hard cut.

### Scene 4: The six spells (11.6–21.0s)
3x2 grid. Each card: prompt bar types `> swarm it`, then the skill name lands with a card-place sound plus a one-line "what it does" from the README. Cards land on beat-grid times and the full grid holds about 1.4s at the end.
Transition: the error pop-up interrupts.

### Scene 5: Be quiet (21.0–23.0s)
The repo's xqc.png pops in with an error buzz. Caption: "chat, be quiet. the agents are cooking."

### Scene 6: Install (23.0–25.0s)
Terminal: `claude plugin install xqcstack@xqcstack`, plus github.com/lucifertrj/xqcstack and "fan project · not affiliated with xQc".
