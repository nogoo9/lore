---
name: omni-action-video
description: >-
  Combat-hardened prompting and polish workflow for Gemini Omni 1.2 Flash action
  shots, START+END keyframe interpolation, V2V polish, and multi-turn 30s
  extensions. Use when generating anime fight clips with Omni, preventing
  teleporting feet, phantom sticks, boomerang dodge orbs, polygon facet leaks,
  or scale collapse, or deciding between painted keyframes vs. stage plates.
  Defers raw CLI flags to gemini-omni-flash-api.
---

# Omni Action Video (Combat Prompting, V2V Polish & Extends)

Production rules for clean, pose-locked, drift-free anime combat on `gemini-omni-1.2-flash`. Always read **`gemini-omni-flash-api`** (if installed) for exact CLI flags and `--previous-interaction-id` syntax.

## Core Reference

- **Direct V2V polish, painted BG + tracking pan, integer-second `-an` trim, 3-turn `--extend` to `30.0s`, and seamless loop:** [references/omni-v2v-polish-and-extend.md](./references/omni-v2v-polish-and-extend.md)

## Verified Action Prompt Laws

1. **Foot-anchor lock:** Edit `END` directly from `START` on identical floor tiles and camera distance — stops bust-to-fullbody teleporting slides.
2. **Settled `END` frame:** Paint `END` in the *aftermath* state (ripples, mist, resting weapon), not peak frozen splash/explosion.
3. **Explicit empty off-hand lock (`0.0–0.5s`):** State *"completely EMPTY open hand/claw with spread fingers — NO stick, handle, weapon, or prop"* so phantom handles don't spawn on opening frames.
4. **Anti-orb dodge rule:** Never use `"comet"`, `"orb"`, `"core"`, `"explodes"`, or `"rockets"` for evasion trails. Require a **100% persistent solid silhouette** moving away, thin translucent ribbon, and **landing *before* impact** (`~0.2–0.3s` gap).
5. **Drop raw low-poly 3D MP4s on locked `START+END` pairs:** Prevents faceted cone snouts and cylinder bracers from leaking onto 2D ink during `0.0–1.2s`.
6. **Single composite scale plate for `4×–6×` fights:** Never feed two equal-sized `1:1` character sheets into a wide 2-shot; keep solo face ECUs separate from wide scale cuts.
7. **Don't hijack rotated keyframe cameras with flat stage plates:** Omit fixed-angle biome plates when painting `14–24mm` worm's-eye, `-32°` high, or Dutch keyframes (attach biome plate in video V2V stage *after* rotated keyframes exist).
8. **Go straight `VACE → 720p` (or `360p` proof → fresh `720p`):** Avoid double-chaining `360p → 720p` if it inherits opening stance holds.
9. **Lock patterned leg panels, armor bulk & arm-hang chirality:** Explicitly name asymmetric trouser colors/panels and limb bulk on wide kicks and tight close-ups so legs/armor don't flip mid-cut. On macro hand/weapon inserts, verify thumb side with the arm in its **actual hang orientation** (a *hanging* right arm facing `→` with palm turned outward puts the thumb `viewer-LEFT` toward the rear/weapon tip — opposite of an upright raised hand!).

## Hard Pre-Spend Gate

Always pause for explicit user confirmation before any Omni video render **`>360p`** (`720p`, `1080p`, `4k`).

## Sibling Skills (By Name)

- Pre-audit layouts & post-review rendered clips with **`fight-ekonte-director`** (Mode B / Mode C).
- Build `START+END` 3D guides via **`action-3d-previs`**; run post-edit timing, flashes, audio vacuums & loops via **`sakuga-post-edl`**.

## Install

```sh
npx skills add nogoo9/lore --skill omni-action-video
```
