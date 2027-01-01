---
name: sakuga-post-edl
description: >-
  Local $0 ffmpeg and Pillow post-production toolkit and sakuga choreographer
  for anime fight scenes and character intro PVs. Use when extracting labeled
  2 fps contact sheets, writing frame-speed EDLs (0.48x–2.65x contrast), adding
  2f stark impact flashes, 3–5f hit-stops, decay shakes, 30–55 Hz sub-bass
  drops, 120ms digital-zero audio vacuums, minimal PV titles, VO ducking, dual
  .srt/.ass subtitles, or seamless crossfade loops.
---

# *Sakuga* Post-Edit, EDL & PV Composer (`$0` Local)

Everything here runs **locally at `$0`** — never overwrite raw masters or prior PV versions. Read `.agents/config/project-production.json` (if present) before VO/TTS, watermark overlays, or subtitle exports.

## References & Scripts

- **Sakuga Choreographer & Frame-Speed EDL guide (velocity contrast laws, scale-illusion framing tricks, copy-paste `sakuga-choreographer` subagent prompt, `L40S`/scale notes):** [references/sakuga-choreographer.md](./references/sakuga-choreographer.md)
- **Local `$0` speed-ramp, `120ms` vacuum + `2f` flash + `3f` hit-stop, minimal PV titles, VO ducking, dual `.srt`/`.ass` export:** [references/sakuga-post-vo-and-pv.md](./references/sakuga-post-vo-and-pv.md)
- **Labeled `2 fps` contact sheet extractor (`uv run`, PEP 723 `pillow`):** [scripts/make_contact_sheets.py](./scripts/make_contact_sheets.py)
- **VO/subtitle/flash helper (`uv run`, PEP 723 `pillow`, cross-platform `serif` default):** [scripts/pv_composer.py](./scripts/pv_composer.py)

## Core Workflow

1. **Inspect before editing:** Run `uv run scripts/make_contact_sheets.py` to pull timestamped `2 fps` sheets and visually flag dead holds, extend-seam freezes, twin weapons, and headroom leaks.
2. **Design velocity contrast (never cruise at `1.0×–1.3×`):** Whip connectors/recoveries at `1.7×–2.65×` (cut flat resets outright), brake telegraphs & apex clashing hits to `0.48×–0.72×`, target a tight `15–19s` highlight reel from `30s` raw.
3. **Punctuate peak strikes deterministically:** Generate `2f` stark dark/cream crimson-bordered flashes (`uv run scripts/pv_composer.py stark-flash`), `2–3f` raw off-white monochrome graphite *genga* cleave frames (`genga_impact`), or `2–3f` saturated attacker-hue elemental impact floods (`hue_impact` w/ white-rimmed silhouette), add `3–5f` hit-stop + `11–18px` exponential-decay shake + `1.04–1.14×` punch-zoom + `30–55 Hz` sub-bass drop + `80–160ms` dead-air vacuum (`0.000` on all buses) before climax frame `0`. Preserve earned consequence holds (fresh-cut exhale, hovering smoke, `2.5–4.0s+` rolling micro-prop or unclenched-hand rim-light coda).
4. **Minimal PV overlays & dual subs:** Avoid crowded floating wiki/dossier cards; stick to opening lower-third, subtle top-left epigraph, closing title, small bottom-right watermark, and dual soft+hard subs (`vo-subs` + `mux-subs`).

## Subagent Quick Spawn (`sakuga-choreographer`)

Use the exact copy-paste system prompt in [references/sakuga-choreographer.md](./references/sakuga-choreographer.md) (Section 4) with `EnableWriteTools: false` to produce the strict JSON EDL (`segments`, `sub_drops`, `music_cue`).

## Sibling Skills (By Name)

- Hand structural/axis/camera defects back to **`fight-ekonte-director`** (Mode C) rather than trying to hide broken choreography in post.
- Use **`anime-action-studio`** to coordinate upstream stages.

## Install

```sh
npx skills add nogoo9/lore --skill sakuga-post-edl
```
