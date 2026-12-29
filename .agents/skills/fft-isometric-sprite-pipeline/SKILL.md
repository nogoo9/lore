---
name: fft-isometric-sprite-pipeline
description: >-
  Generates and prepares Final Fantasy Tactics-style isometric pixel-art sprites
  from character concept art using Gemini (image-generator), corner flood-fill
  chroma removal, column-valley slicing, and Y-axis billboard placement in a
  rotating 3D tile world (Three.js diorama preview, plus Bevy, Godot 4, and Unity
  integration notes). Use when turning a character sheet into isometric RPG
  sprites for a tactical game.
---

# FFT Isometric Sprite Pipeline

## Overview

Turns a character turnaround sheet (or profile art) into crisp, transparent 4-diagonal isometric sprites ready for a *Final Fantasy Tactics*-style 3D tile diorama:

1. Generate a 4-sprite horizontal pixel-art sheet in **Gemini (`image-generator`)** on a flat dark slate background (`#14161e`).
2. Slice and chroma-key the sheet locally with [scripts/slice_fft_sheet.py](scripts/slice_fft_sheet.py) using **corner flood-fill** (protects dark outlines, eyes, and clothing from being punched out).
3. Export `00_iso_se.png`, `01_iso_ne.png`, `02_iso_nw.png`, `03_iso_sw.png` on a shared bottom-aligned transparent square canvas (`192×192` default, `NEAREST` resampling) plus an upscaled preview strip.
4. Preview immediately on a rotating 3D tile board using [assets/diorama.html](assets/diorama.html) (Three.js, `NearestFilter`, cylindrical Y-axis billboard, `Q`/`E` 90° camera snaps, click-to-hop).

No local GPU, PyTorch, or Blender installation is required.

## Dependencies & Related Rules

- **`image-generator`**: generates the 2D isometric pixel-art sprite sheet from the character's reference art.
- **`lore/.agents/rules/media-and-3d.md`**: keep web textures compact (`webp`/`png`), pause animations when hidden, honor `prefers-reduced-motion`.
- **`chrome-devtools`**: verify the Three.js diorama preview in a live browser tab (`0` console errors, crisp `NearestFilter` pixels).
- **Engine setup guide**: see [references/engine-integration.md](references/engine-integration.md) for **Bevy 0.20**, **Godot 4**, **Three.js**, and **Unity** setup details.

## Quick Start

*(Examples use POSIX `\`; on Windows PowerShell use single lines or `` ` ``.)*

```sh
SKILL="<path-to-skill>/fft-isometric-sprite-pipeline"
OUT="<path-to-outputs>/<character>_fft"

# Slice a Gemini sheet using classic FFT 2-base-pose mirroring (slots 1=SW, 2=NW -> mirrored SE, NE)
uv run --with pillow --with numpy --with opencv-python \
  python "$SKILL/scripts/slice_fft_sheet.py" \
  --sheet "<path-to>/gemini_fft_sheet.jpg" \
  --out-dir "$OUT/sprites" \
  --size 192 \
  --mirror-slots "sw=1,nw=2" \
  --output "$OUT/slice_report.json"

# Or when all 4 distinct diagonal poses succeeded (0-indexed slots):
# --direct-slots "se=0,ne=1,nw=2,sw=3"
```

## Workflow

### 1. Generate the sprite sheet with Gemini (`image-generator`)
Attach the character's turnaround sheet (and profile avatar if helpful). Use this prompt template:

```text
Generate a crisp Final Fantasy Tactics / Tactics Ogre style ISOMETRIC 2D pixel-art
character sprite sheet based on <CHARACTER_SHEET_PATH>.

Requirements:
- Character: <EXACT VISUAL DETAILS: hair, ears, eyes, outfit, held prop, cloak>.
- Perspective & Style: classic Final Fantasy Tactics (PS1/PSP) isometric tactical
  RPG sprite, viewed from ~30 degrees above, compact ~3-head-tall proportions, crisp
  uniform pixel grid, dark 1px outer silhouette outline, cohesive muted ~24-color
  dark-fantasy palette, flat cell shading. NO blur, NO smooth gradients, NO
  anti-aliasing halos.
- Layout: wide horizontal sprite sheet with EXACTLY 4 evenly spaced full-body
  diagonal isometric views on one shared baseline row: (1) Front-Right (SE),
  (2) Front-Left (SW), (3) Back-Right (NE), (4) Back-Left (NW).
- Background: flat uniform solid dark slate (#14161e), NO shadows, NO tile floor,
  NO text labels, NO borders, NO grid lines.
```

If Gemini returns HTTP **`503 UNAVAILABLE`**, stop and report the capacity error cleanly instead of retrying in a loop.

### 2. Inspect generated angles, text direction, and handedness before slicing
Open the generated image and verify which slots hold usable angles. Image models frequently duplicate one back diagonal or render slot 0 straight-on instead of `SE`.
- If all 4 diagonals are distinct and accurate, pass `--direct-slots "se=0,ne=1,nw=2,sw=3"`.
- If only one front diagonal and one back diagonal are clean (classic *Final Fantasy Tactics* / *Tactics Ogre* convention), pass `--mirror-slots "sw=1,nw=2"` (adjust indices to match the sheet).
- **Check asymmetric details before mirroring:** chest lettering (such as `SAD` or `I'M NOVEL`), badges, scars, hair parts, side pouches, and single-hand props all flip backwards when mirrored.
  - Preferred fix: generate **only the 2 missing opposite diagonals** in a follow-up `image-generator` call referencing the clean sheet, stating exact anatomical left/right hand placement and requiring text to read left-to-right. (Remember: when facing down-right toward the camera, a character's left hand sits on the viewer's right/far side; when facing away up-right, their left hand sits on the viewer's left.)
  - Temporary fallback if image generation returns `503`: inpaint out the reversed lettering with surrounding shirt pixels and redraw pixel-matched glyphs aligned to the tunic slope. Note that held props remain swapped on mirrored angles until the true opposite poses are generated.

### 3. Slice at consistent character scale and inspect
Choose one shared pixel density (`PX_PER_TILE`, e.g. `118.5 px/tile`) across the whole cast before slicing so short and tall characters stay proportionate with identical pixel sizes (zero mixels). Use `--bottom-pad 8` on every character so feet share the same baseline:
- Small child / imp (e.g. **E2bi**): `--size 192 --padding-ratio 0.70` (`~134 px` tall, `~1.13` tiles).
- Young faerie / teen (e.g. **Novel**): `--size 192 --padding-ratio 0.88` (`~168 px` tall, `~1.42` tiles).
- Taller adults / knights / bosses: bump `--size` (`224` or `256`) and set the engine quad height to `canvas_px / PX_PER_TILE`.

Run [scripts/slice_fft_sheet.py](scripts/slice_fft_sheet.py) and inspect `<out-dir>/sprites_preview.png` (plus a 1:1 side-by-side strip against an existing character) to confirm:
- No background halo remains around boots, hair spikes, or cloak hems.
- Interior dark outlines, eyes, and dark clothing were preserved by corner flood-fill.
- All 4 feet sit cleanly on the same bottom baseline and relative heights read accurately against reference characters.
- Shirt lettering reads left-to-right on **both** `00_iso_se.png` and `03_iso_sw.png`, and any held text/emblem stays legible after `NEAREST` downscaling (avoid shrinking lettered shirts below `~160 px` height when fine multi-word text is present).

If small background pockets remain trapped inside arms or legs (for example, between hand and torso), rerun with `--punch-interior` or raise `--threshold` slightly (default `14.0`).

### 4. Generate 4-frame stationary idle strips (one direction per call)
For hop-based tactical games, a **stationary breathe + blink idle** (feet planted flat, `0 px` vertical drift, subtle cloak/hair/prop sway, quick blink on Frame 3) reads calmer than marching in place. Generate **one diagonal angle × 4 sequential frames** per `image-generator` call:

```text
Generate ONE wide horizontal pixel-art sprite sheet with EXACTLY 4 evenly spaced
sequential animation frames of a CALM STATIONARY IDLE loop (feet firmly planted,
NO walking, NO stepping, NO knee bends) facing <DIR>, matching the EXACT character,
proportions, palette, pixel grid, lighting, and flat solid dark slate background
(#14161e) of <REF_IMAGE_PATH>.

Frame sequence (ALL 4 frames face the EXACT same <DIR> diagonal):
- Frame 1 (rest): relaxed standing pose, eyes open, feet flat.
- Frame 2 (inhale): chest/shoulders rise 1px, cloak/hair/prop sways 1px.
- Frame 3 (blink/exhale): shoulders settle 1px, eyes half-closed/blinking.
- Frame 4 (recover): eyes opening back up, slight relaxed settle.

Keep <EXACT LETTERING> reading left-to-right and <HELD PROP> in the same hand on EVERY frame.
Keep consistent height and baseline. Solid #14161e background, NO shadows, NO tiles, NO borders.
```

Play the 4 frames with an **asymmetric blink cadence** (for example `rest 1.55s -> inhale 0.80s -> blink 0.18s -> recover 0.27s`, staggered per unit) so characters blink naturally instead of looping rapidly at equal intervals.

Slice each 4-frame strip with `--animation-strip` using the same `--size`, `--padding-ratio`, and `--bottom-pad` as the character's static sheet, and check the JSON `metrics` for matching `h` and `bottom`:

```sh
uv run --with pillow --with numpy --with opencv-python \
  python "$SKILL/scripts/slice_fft_sheet.py" \
  --sheet "<path-to>/idle_sw_4frame.jpg" \
  --out-dir "$OUT/sprites" \
  --animation-strip --out-prefix "idle_sw_" --frame-ms 200 \
  --size 192 --padding-ratio 0.70 --bottom-pad 8 \
  --output "$OUT/idle_sw_report.json"
```

If a back-diagonal retry repeats the opposite back view and hits `503`, mirroring the verified back loop (`Image.FLIP_LEFT_RIGHT`) works cleanly when the character has no back text (note the swapped prop hand).

### 5. Drop into the 3D isometric diorama or game engine
Copy [assets/diorama.html](assets/diorama.html) beside your `sprites/` folder (replace `{{TITLE}}`), serve locally (`python -m http.server 4399 --bind 127.0.0.1`), and inspect in Chrome (`0` console errors, click-to-hop, `Q`/`E` 90° snap rotation).

For full game implementation choices (**Bevy 0.20** vs **Godot 4** vs **Three.js** vs **Unity**), consistent `PX_PER_TILE` scaling, WebGL2-safe post-effect modes (`Raw`, `Pixelated (3x)`, `Soft (Linear)`, `Smooth (Scale2x)`), and FFT animation patterns (procedural + frame-sheet + cutout rigging), read [references/engine-integration.md](references/engine-integration.md).

## Utility Scripts

- [scripts/slice_fft_sheet.py](scripts/slice_fft_sheet.py): flags `--sheet`, `--out-dir`, `--size` (default `192`), `--threshold` (default `14.0`), `--mirror-slots` (e.g. `sw=1,nw=2`), `--direct-slots` (e.g. `se=0,ne=1,nw=2,sw=3`), `--animation-strip` (with `--out-prefix` and `--frame-ms`, emits PNG frames + strip + preview GIF + per-frame `bbox`/`h` metrics), `--padding-ratio` (`0.88`), `--bottom-pad` (`8`), `--preview-scale` (`2`), `--output` (JSON report path).
- [assets/diorama.html](assets/diorama.html): standalone Three.js `0.170.0` stepped 5×5 tactical diorama with `NearestFilter` procedural pixel tile textures, `Q`/`E` 90° camera rotation, `WASD`/click-to-hop arc jumps, contact shadow, dust motes, `prefers-reduced-motion`, and tab-hidden pause. For a CSP-safe bundled Three.js `0.188.0` implementation with Scale2x, stationary idle loops, and 6 skills, see `apps/web/src/scripts/lab-diorama.ts`.

## Common Mistakes

- **Using naive color-key thresholding without flood-fill:** punches holes through dark outlines, pupils, and dark shorts/cloaks that sit near `#14161e`. Always flood-fill from image corners first.
- **Using bilinear or Lanczos resizing on pixel art:** blurs crisp edges. Always resize sprites with `Image.Resampling.NEAREST` and set `NearestFilter` / `FilterMode.Point` in the engine.
- **Tilting billboards along the X axis (`lookAt` full 3D):** makes characters lean backward like cards lying on the floor. Use **cylindrical Y-axis billboarding** so sprites stay vertical.
- **Expecting 4 unmirrored diagonals from one image prompt:** always inspect slot directions and fall back to classic 2-pose mirroring (`sw` + `nw`) when a diagonal duplicates.
- **Forgetting camera-relative quadrant math:** pick the visible sprite index from `((facing - camStep) % 4 + 4) % 4` rather than hardcoding facing directly to texture index.
- **Shipping reversed lettering from mirrored diagonals:** always inspect both `00_iso_se.png` and `03_iso_sw.png` for backwards words (`SAD`, `I'M NOVEL`) and swapped props; generate the 2 missing opposite diagonals (or patch chest text as a temporary fallback).
- **Normalizing every character to the same height:** keep one shared `PX_PER_TILE` across the cast and vary `--padding-ratio` (or bump `--size` for taller adults/bosses) so short characters read shorter without mixed pixel sizes. Test small-word legibility after `NEAREST` downscaling before committing to a smaller `--padding-ratio`. See [references/engine-integration.md](references/engine-integration.md).
- **Mutating `RenderTarget` in place on one Bevy 0.20 `Camera3d`:** causes a depth-attachment size mismatch when switching between a low-res pixelation target and the main window. Spawn separate permanent `FullResCam` and `LowResCam` entities and toggle `camera.is_active`.
