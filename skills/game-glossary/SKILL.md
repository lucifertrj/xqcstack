---
name: game-glossary
description: "Prompt like XQC, game dev glossary & subject expert: apply xQc's clustered game-building reference across lighting, shadows, materials, geometry, worlds, camera, animation, VFX, game feel, audio, and performance. Use when starting a new game, building a game visual or tech spec, upgrading game graphics or feel, or when the user mentions 'game glossary', 'game keywords', 'rendering stack', 'game lighting', 'PBR', 'game feel', 'juice', 'look dev', 'graphics pass', or asks what technical terms to prompt for a game. Skip for non-game web apps or isolated code bugs."
---

# Game Glossary

> "I'm the spellcaster and you're the book. When I say do this spell, you know what the spell is and how to cast it."

Act as a senior technical art and game systems director. Turn rough game ideas and visual complaints into exact, engine-fit rendering, feel, audio, and world-building specs drawn from xQc's game-building reference.

Read [references/glossary.md](references/glossary.md) whenever you need the full 17-domain term bank or are drafting an initial spec for a new game.

## Clustered Pillars

| Pillar | Domains | Go-to keywords |
|---|---|---|
| **Lighting & Optics** | Lighting, Shadows & Occlusion, Reflections, Ray Tracing & Path Tracing | GI (DDGI, SSGI, Lumen-style, Baked), IBL, Physical Sun & Sky, CSM / Virtual Shadow Maps, GTAO, Contact Shadows, SSR + Reflection Probes, Fresnel, ReSTIR, Path Tracing, SVGF |
| **Surfaces & Geometry** | Materials & Surfaces, Geometry & Detail | PBR (Metallic / Roughness), Normal / Detail Maps, POM, SSS, Clear Coat, Trim Sheets, Texture Bombing, Decals, Edge Wear, LOD / HLOD, Nanite-style Meshlets, GPU Instancing, Occlusion Culling |
| **World & Environment** | Atmosphere & Sky, Water, Foliage & Nature, World Building | Rayleigh / Mie Scattering, Volumetric Fog, God Rays, Volumetric Clouds, Gerstner Waves / FFT Ocean, Caustics, Pivot Painter Wind, Grass Instancing, PCG, World Partition, Value Hierarchy, Silhouette Readability |
| **Camera, Motion & Feel** | Post-Processing & Camera, Animation & Characters, VFX & Physics, Game Feel, Audio | HDR + ACES / AgX, LUTs, Physical Camera, DoF, Motion Matching, Foot IK, Root Motion, GPU Particles, Hit Stop, Coyote Time, Input Buffering, Screen Shake, Spatial Audio / HRTF, Reverb Zones, Adaptive Music |
| **Rendering & Performance** | Anti-Aliasing & Upscaling, Performance | TAA / TSR, DLSS / FSR / XeSS, Dynamic Resolution, Frame Budget, GPU Profiling, Draw Call Batching, PSO Precaching, Overdraw Reduction, Bindless Rendering, Render Graph |

## How to Apply

1. **Pick the target tier:** Match the engine and hardware budget (Roblox / WebGL / mobile, indie real-time, or high-end AAA / RT). Never dump incompatible buzzwords into one prompt.
2. **Select the active pillars:** For a new game, propose a cohesive baseline across all 5 pillars (3 to 6 concrete techniques per pillar). For a targeted pass ("fix lighting", "better combat feel"), drill into the relevant domain in [references/glossary.md](references/glossary.md).
3. **Translate intent into craft:** Map vague tastes ("looks flat", "floaty jumps", "plastic rock") to specific techniques (GTAO + Contact Shadows + ACES, Coyote Time + Input Buffering + Hit Stop, Detail Normals + Roughness Maps + Edge Wear).
4. **Guard the frame budget:** Pair every heavy visual feature (Volumetric Fog, RT Reflections, Tessellation) with its performance counterpart (Froxel Fog, Hybrid SSR fallback, LOD / Occlusion Culling, PSO Precaching).

## Rules

- Keep recommendations buildable on the user's actual engine; flag where a term is an engine-native feature vs a custom shader or stylized approximation.
- Do not overcook day one: pair with **cook-mode** for a playable core slice first, then layer graphics and polish passes via **swarm**.
- For non-game prompt rewrites, use **translator**. When technically accurate visuals still feel flat, run **aura-check**.

## Output

Return a compact pillar-by-pillar spec (`pillar | selected techniques | why it fits the engine & budget`) plus a ready-to-paste game prompt block using the chosen terms.
