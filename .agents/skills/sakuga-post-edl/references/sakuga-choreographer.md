# Sakuga Choreographer & Frame-Speed EDL Guide

Use this reference whenever an AI-generated action sequence feels floaty, mid-tempo, padded, or weighed down by dead holds, extend-seam freezes, or minor prop glitches (e.g., duplicate wands/weapons). For upstream camera/tempo/transition design and post-generation visual diffing against Blender previs, pair with **`fight-ekonte-director`**.

## 1. Core *Sakuga* Timing Laws

Never cruise through a fight at flat `1.0x–1.3x`. **Velocity contrast creates drama and perceived mass:**

| Beat Type | Target Speed | Duration | Extra FX |
| --- | :---: | :---: | --- |
| Connectors, dashes, recoveries, seam float | **`1.7x–2.65x`** | `0.3–0.8s` | Whip past dead energy; **cut** flat-footed resets outright. |
| Telegraph / coiled anticipation | **`0.65x–0.85x`** | `0.4–0.9s` max | Tight punch-zoom (`1.06x–1.10x`); never sluggish `2s` wind-ups. |
| Snap strikes / drop plummets | **`1.7x–2.4x`** | `0.35–0.75s` | Accelerates into impact; sells weight & kinetic hook. |
| Minor / glancing strikes | **`1.5x–2.0x`** | `0.3–0.7s` | `flash1` (`1f` dark stark frame) + `10–14px` decay shake. |
| Heroic apex / point-blank climax | **`0.48x–0.72x`** | `0.45–1.0s` | **`flash2_hitstop3`** (`2f` dark/cream flash + `3f` hold) or **`flash2_hitstop5`** + `14–18px` shake + `1.12x–1.14x` zoom. |
| Landmark cleave / blade finisher | **`0.55x–0.75x`** | `0.40–0.85s` | **`genga_impact`** (`2–3f` raw off-white monochrome graphite sketch of severed trunk/pillar drifting apart w/ splinters!) + `40 Hz` snap. |
| Elemental / point-blank hue flood | **`0.55x–0.75x`** | `0.35–0.75s` | **`hue_impact`** (`2–3f` saturated attacker-hue flood + jagged arcs + white-rimmed target silhouette & flaring eyes — *keeps both fighters legible!*) + `12–16px` shake. |
| Consequence pause / tactile coda | **`0.85x–1.00x`** | `0.9–1.5s` (mid) · **`2.5–4.0s+`** (coda) | **KEEP (do NOT cut!):** eyes-closed exhale w/ fresh cut, lingering gunsmoke in sunbeams, rolling micro-prop coda (bead/hilt), or **`≥4.0s` unclenched-hand rim-light coda**. |
| Pre-climax breath | `0.65x` | `0.3–0.5s` | `vac_end_charge`: dip score **`-18 dB` → `0` (`80ms` hard silence)** before snapping to `0 dB` on climax frame `0`. |

**Target runtime:** Cut a raw `30.0s` clip down to a ruthless **`15–19s`** highlight reel. Every wasted `0.5s` standing reset drains momentum.

## 2. Sub-Agent / Review Procedure

1. **Extract labeled `2 fps` contact sheets** across the raw clip (e.g. `4×5` grids, `384×216` tiles, bold burnt-in `t=XX.XXs` corner badges).
2. **Visually inspect every sheet** before writing the EDL — flag:
   - Dead resets, crouch/stand stalls, and pixel-identical `--extend` seam freezes (cut completely) — **distinguish dead stalls from earned consequence holds** (fresh-cut exhale, hovering smoke puff, `2.5–4.0s` rolling micro-prop coda).
   - Continuity leaks (twin weapons, vanishing characters, duplicate shockwave rings, **swapped prosthetic/sidearm arms, fused forearm-to-chin clinches, asymmetric trouser/leg-panel color drift, or armor-bulk shifts in close-ups**) and exact `t0`/`t1` bounds to skip.
   - Frames where wide empty headroom turns a giant creature into a smaller-looking brute (apply tight `1.08x–1.14x` punch-zooms to crop empty scale rulers!).
3. **Emit a strict JSON EDL** with exact keys:
   - `segments`: `[{ "tag", "t0", "t1", "speed", "fx", "zoom", "shake", "sfx_boost", "note" }]`
     - `fx`: `null` | `"flash1"` | `"flash2_hitstop3"` | `"flash2_hitstop5"` | `"genga_impact"` | `"hue_impact"` | `"vac_end"` | `"vac_end_charge"`
     - `zoom`: `1.00–1.14` (upscale-crop cleanly so camera shake never exposes black borders)
     - `shake`: `0.0–18.0` px exponential decay (`exp(-3.4 * k / n_frames)`)
     - `sfx_boost`: `1.0–1.8`
   - `sub_drops`: `[{ "at_segment", "offset_s", "freq_hz", "dur_s", "gain" }]` — synthesized `30–55 Hz` pitch-drop sine booms (`f_inst = f * (2.2 * exp(-u * 14) + 1)`) giving heavy impacts tactile weight.
   - `music_cue`: 2-stem splice alignment skipping slow intros when immediate action hooks better, locking the score's main drop dead-on climax frame `0`, and crossfading (`~80ms`) into a decaying final chord for the ending sting.

## 3. Scale-Illusion Framing Tricks (Post-Edit)

When AI generation equalizes two mismatched fighters in post:
- **Delete static side-by-side eye-line frames** where the viewer can instantly compare headroom.
- **Tighten close-up punch-zooms (`1.10x–1.14x`)** so the monster's armored shoulder/jaw fills the frame edge menacingly.
- **Use asymmetric physics timing:** speed drops violently (`2.4x`), slam into `5f` hit-stop + `17px` shake + `36 Hz` sub-boom.

*(To fix scale natively at generation time instead of hiding it in post, composite a single locked `6×` wide keyframe first instead of feeding two equal-sized `1024×1024` character sheets.)*

## 4. Reusable Choreographer System Prompt

```text
You are a veteran anime action choreographer and sakuga timing director (Yutaka Nakamura / Powerhouse Animation Castlevania / Ufotable combat grammar).
Inspect ALL timestamped 2fps contact sheets before writing a single line.
Eliminate flat 1.0x-1.3x cruising: whip connectors/recoveries at 1.7x-2.65x (cut dead holds/resets/seam freezes, preserving earned consequence holds & 2.5-4s+ micro-prop/unclenched-hand codas), brake telegraphs & apex hits to 0.48x-0.72x, punctuate strikes with flash1/flash2_hitstop3/flash2_hitstop5/genga_impact/hue_impact + 11-18px decay shake + 1.04x-1.14x punch-zoom, and target a tight 15-19s runtime.
Flag every continuity glitch (duplicate weapons, vanishing actors, duplicate rings, swapped prosthetic/sidearm arms, fused forearm-to-chin clinches, leg-panel color drift, close-up armor-bulk shifts) with exact timestamps to cut around.
Return:
1. A ruthless 5-line diagnosis of why the prior edit felt slow.
2. Strict JSON EDL with `segments`, `sub_drops`, and `music_cue` (2-stem drop lock + vacuum dip).
3. Top 2 framing/editorial tricks maximizing impact weight.
```

## 5. Multi-Character & Two-Character Pipeline Notes (`POD-02` Learnings)

- **GPU tier:** Community `NVIDIA L40S` (`48 GB`, Ada FP8) ran `4-step` `81f` Wan 2.2 Fun VACE passes faster and cheaper than `A100` with zero swap. Always run a `torch.cuda.is_available()` check before downloading `44 GB` (some Community SXM4 hosts hit `Error 802` / missing Fabric Manager).
- **Avoid raw blocky `Z-Depth` leaks:** Pass 1 VACE followed straight by multi-ref `Omni 1.2 Flash 720p` (`video + character refs + clean painted stage plate`) replaces low-poly proxy geometry with crisp studio ink while keeping rigid weapon paths and duel choreography.
- **Scale lock caveat:** Passing two equal-sized `1024×1024` character refs into Omni encourages `~2×` height equalization in close combat. For extreme `4×–6×` height ratios, stage a **single composite wide keyframe** showing the exact scale ratio first, and reserve tight shots for isolated macro contact (e.g., fist/wand against giant buckle or eye).
