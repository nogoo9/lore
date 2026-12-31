---
name: fight-ekonte-director
description: >-
  Dedicated fight-scene e-konte storyboard director and action-style selector.
  Use when choosing a combat/movement style (Dragon Ball, Castlevania, Vinland
  Saga, CQC/John Wick, Attack on Titan aerial, Wuxia/Fog Hill, Webgen, Colossal
  Boss, Chase/Parkour, Character Profile Intro PV, or Spellcaster/Mage Duel), designing Blender camera
  and transition blueprints (Mode A), auditing previs mockups before spending
  credits (Mode B), or diff-reviewing finished animated shots against previs
  to issue isolated re-roll tickets (Mode C).
---

# Fight *e-konte* Director

Design, audit, and diff-review fight scenes and character moveset showcases using real anime/cinema combat grammar — never unmotivated zig-zag Dutch tilts or literary comic panel gimmicks.

## Load the Reference You Need

- **11 curated fight & movement styles (camera, roll policy, tempo wave, transitions, FX signatures, quick selector, anti-patterns):** [references/fight-action-styles-taxonomy.md](./references/fight-action-styles-taxonomy.md)
- **Dedicated `fight-ekonte-artist` specialist (copy-paste `define_subagent` prompt, Mode A/B/C checklists, 6-gate diff rubric, re-roll ticket & shot-card templates):** [references/fight-ekonte-artist.md](./references/fight-ekonte-artist.md)

## The 3 Modes

| Mode | When to Run | Inputs Required | Output |
| --- | --- | --- | --- |
| **A — Design** | Before blocking a new Blender previs or *e-konte* | Scene goal, style pick (`#1–#11`), cast/axis/canon | Full shot-by-shot *e-konte* table (coords, lens, pitch/roll°, inertia path, Hold/Burst purity, `max/min ≥ 2.5×` wave, transitions, audio cues) — doubles as the timing spec for the `$0` Leica-reel animatic before video spend |
| **B — Previs Audit** | **Before** spending paid image/video credits | Rendered board + arc/flip proof + animatic MP4 + Blender script | `PASS` / `CONDITIONAL` / `RE-BLOCK` verdict catching floating geometry, wrong axis/hidden weapon arm, static tripods, Dutch zig-zags, Hold+Burst mixing, fake hero-fill %, moon/pillar clashes, script bugs |
| **C — Animation vs. Previs Diff** | **After** rendering animated shots | Animated video/`2 fps` sheets/audio + locked previs shots | `6`-gate `/10` scores, drift timestamps, split into **`POST-EDIT ($0)`** (`sakuga-post-edl`) vs **`RE-ROLL (isolated)`** tickets |

## Sibling Skills (By Name)

- Invoke **`action-3d-previs`** to block or fix `.blend` multi-camera geometry and kick/flip physics.
- Invoke **`sakuga-post-edl`** for `$0` post-edit fixes flagged by Mode C (speed-ramps, flashes, hit-stops, vacuums, sub-drops).
- Invoke **`omni-action-video`** or **`wan-vace-runpod`** to re-roll isolated failing shots only.
- Use **`anime-action-studio`** when orchestrating all stages end-to-end.

## Install

```sh
npx skills add nogoo9/lore --skill fight-ekonte-director
```
