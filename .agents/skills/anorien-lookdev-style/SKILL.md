---
name: anorien-lookdev-style
description: >-
  Re-renders character turnaround sheets and key art in the dark-fantasy
  semi-realistic painterly 3D look-dev / digital maquette style established on
  Anorien's turnaround sheet (no heavy ink outlines, subsurface porcelain skin
  shading, weathered matte fabrics, muted overcast lighting, milky parchment
  backdrop). Use when matching another character to Anorien's look-dev sheet
  style or generating cohesive 3D maquette turnaround references in Lore.
---

# Anorien Look-Dev Style

## Overview

Matches any character turnaround sheet or concept reference to the **dark-fantasy semi-realistic painterly 3D look-dev / digital maquette** style established in `anorien-turnaround-v1-spiral.webp` (also called **painted resin-figure look-dev** or **Gothic-whimsical porcelain BJD realism** — similar in finish to *Arcane*, *Dishonored*, *Little Nightmares*, or *FromSoftware* character look-dev sheets).

## Dependencies & Related Rules

- **`image-generator`**: generates the painterly 3D look-dev turnaround from paired style + identity references.
- **`lore/.agents/rules/media-and-3d.md`**: keep web exports compact (`webp`), preserve descriptive `alt` text, and subtly hide the creator mark **`e2`** inside the artwork itself (embossed leather, wood grain, stitching, stone) rather than as a corner watermark.
- **`lore/.agents/rules/content-and-voice.md`**: when adding a finished sheet to the site, use fresh R2 keys (`-v2`, `-v3`) and keep public captions free of production-meta filler.

## Style Hallmarks (Target Specification)

1. **Zero ink outlines:** No black contour lines or comic crosshatching. Define silhouettes purely via value shifts, ambient occlusion, and soft diffused rim light.
2. **Subsurface & porcelain skin shading (optional Anorien mood intensity):** Standard pass keeps balanced cool-ivory subsurface skin; the **pale/weathered Anorien mood** deepens pale porcelain-ivory skin with dusty rosy-umber under-eye hollows, tear-trough blush, and heavier weathered fabric/felt patina.
3. **Proportions & silhouette:** Tall, slender, slightly fragile ~8-to-8.5-head-tall look-dev stance with narrow shoulders, slim wrists, delicately splayed pale fingers, and elongated legs (preserve the subject's own face shape so they stay recognizable rather than cloning Anorien's face).
4. **Weathered, material-driven patina:** Distinct micro-roughness across matte felt, frayed/sun-faded knitwear, woven plaid/cloth creases, scuffed dry saddle leather, tarnished oxidized brass/bronze, porous dry wood, matte wax, and wispy translucent hair strands breaking the silhouette. Zero glossy plastic/vinyl highlights.
5. **Muted palette & overcast lighting:** Lower-contrast, softly diffused top-front daylight over a milky warm off-white / dusty cream-grey studio parchment backdrop with hairline height guides and soft diffuse contact shadows. Keep focal accents restrained (one tarnished metal gleam, candle bloom, or eye glint).
6. **Clean turnaround layout:**
   - Top left: `<NAME> — <EPITHET>` / `CHARACTER TURNAROUND & MODEL SHEET • 3D PRODUCTION REFERENCE`
   - Center row (shared baseline): `FRONT VIEW (ORTHOGRAPHIC)`, `THREE-QUARTER VIEW`, `SIDE PROFILE VIEW`, `BACK VIEW`
   - Right column callouts: `HEAD DETAIL`, familiar studies, and material/prop study.

## Workflow (2-Pass Anti-Outline Recipe)

### 1. Ask about optional pale/weathered Anorien mood before Pass 2
Before launching Pass 2, ask the user whether they also want the stronger Anorien mood treatment:
- **Paleness & under-eye hollows:** *"Should I also make the face paler with rosy-umber under-eye hollows (tear-trough blush) to match Anorien's haunted porcelain look?"*
- **Weathered patina:** *"And add slightly more weathered, dust-faded, frayed fabric and felt patina?"*

If yes, append this modifier block to the Pass 2 prompt:
```text
Extra Anorien-mood treatment:
- Skin: noticeably paler desaturated cool-ivory porcelain skin with delicate dusty
  rosy-umber under-eye hollows, subtle tired tear-trough blush, faint redness on
  the tip of the nose, ears, inner eye corners, and finger joints, and soft muted
  matte dusty-rose lips. Keep the character's own face shape and expression.
- Weathered patina: visibly more aged, dusty, sun-faded, and lived-in fabrics and
  felts — softer frayed hems, slight pilling/fuzz on knitwear, subtle worn mottling
  and dust along hat brims and boot toes, matte dry scuffs on leather, muted yarn
  wear on stitched dolls. Zero clean factory-new surfaces.
```

### 2. Prepare a lineless identity reference first (critical)
Do **not** feed a heavy 2D black-ink turnaround directly into a single-step style-match prompt expecting Anorien's look-dev finish — image models cling strongly to ink lines in the identity reference.
- **Pass 1 (if starting from 2D lineart):** Phrase the prompt as a **brand-new lineless 3D studio maquette / film look-dev render** using the inked sheet only as a costume/layout blueprint (never say *"convert"* or *"keep identical to reference"*, or the model copies black ink lines straight over).
- **Pass 2 (style-lock to Anorien):** Generate the final sheet using **two lineless references**:
  1. **Primary style, lighting, proportion & backdrop anchor:** [assets/anorien-turnaround-anchor.webp](./assets/anorien-turnaround-anchor.webp) *(bundled inside this skill so it works standalone anywhere)*.
  2. **Identity, outfit, familiars & prop reference:** the lineless Pass 1 output from above (or an existing lineless render).
- **2K master output (`gemini-api`):** When `gemini-nano-banana-3` hits `HTTP 503` or you need crisp 2K masters (`2752×1536` for `16:9`, `1792×2400` for `3:4`), use `gemini-api image` (`gemini-nano-banana-2.1` default) with `--image-size 2K --aspect-ratio <16:9|3:4> --output-mime-type image/jpeg` (see the `gemini-api-cli` skill).

### 3. Prompt template (Pass 2)

```text
Generate ONE 16:9 horizontal character turnaround sheet transforming <CHARACTER>
into the EXACT art style, lighting, weathered material patina, and backdrop of
ANORIEN's turnaround sheet.

IMPORTANT: BOTH references are already lineless 3D look-dev renders (do NOT add
black ink outlines anywhere):
1. PRIMARY STYLE, PROPORTIONS, LIGHTING & FACIAL-SHADING ANCHOR:
   <SKILL_DIR>/assets/anorien-turnaround-anchor.webp
2. OUTFIT, CHARACTER, FAMILIARS & PROP IDENTITY REFERENCE:
   <PATH_TO_LINELESS_CHARACTER_SHEET>

Style target:
- Zero heavy ink outlines, zero comic crosshatching, zero glossy plastic highlights.
  Separate every edge strictly with value shifts, ambient occlusion, and soft rim light.
- Porcelain-doll / Gothic-whimsical realism: pale desaturated ivory skin with dusty
  rosy-umber subsurface blush and subtle tired hollows around the lower eyelids and
  inner eye corners, faint scattering on nose tip, ears, lips, and knuckles, wispy
  translucent hair strands breaking the hat/shoulder silhouette. Keep <CHARACTER>'s
  own recognizable face shape and expression.
- Proportions: slender ~8-to-8.5-head-tall look-dev silhouette matching Anorien's
  relaxed neutral orthographic stance across all 4 views.
- Weathered patina: distressed, sun-faded, dusty matte fabrics, frayed hems, scuffed
  dry leather, tarnished dull metal, porous wood, matte felt/yarn stitching on familiars.
- Backdrop & light: softly diffused overcast daylight on a milky warm cream-grey
  studio parchment backdrop with faint hairline height guides and soft contact shadows.
- Layout & exact labels (verify spelling):
  - Top left: "<NAME> — <EPITHET>" / "CHARACTER TURNAROUND & MODEL SHEET • 3D PRODUCTION REFERENCE"
  - Views: "FRONT VIEW (ORTHOGRAPHIC)", "THREE-QUARTER VIEW", "SIDE PROFILE VIEW", "BACK VIEW"
  - Right column: "HEAD DETAIL (<NOTE>)", <FAMILIAR LABELS>, <PROP STUDY LABEL>.
- Keep any prop text (<EXACT TEXT>) spelled accurately, and subtly hide a tiny embossed
  "e2" maker's mark on leather, wood, or stone (never a corner watermark).
```

If `image-generator` returns **`HTTP 503 UNAVAILABLE`**, stop and report the capacity error cleanly instead of retrying in a loop.

### 4. Inspect every detail side by side against Anorien
Open the generated sheet at high resolution alongside `anorien-turnaround-v1-spiral.webp` and verify:
- **No residual comic ink lines** around eyes, boots, fingers, or hat brims.
- **Identity & consistency across all 4 views:** hair, glasses/jewelry, outfit seams, **familiars' eye style** (e.g., button vs. round eyes), and **small prop attachments** (dangling charms, ribbons, keys) present in both the `THREE-QUARTER VIEW` and the prop callout.
- **Every label & stamped prop word** spelled accurately (zoom in on tight bag/label areas — AI models frequently turn `FOR` into `FOE`/`63R`). Fix tiny label typos cleanly via OpenCV inpainting + matched rotated font rather than burning extra image-gen retries.
- **Backdrop & shadow harmony:** milky warm cream-grey parchment matches Anorien closely enough to sit side by side in `/characters/`.

### 5. Archive & publish (only when requested)
1. Save the master JPG in your local media archive (`sources/ai-art/concept-art/<character>/`; see `.agents/local/paths.local.json` for machine-specific path).
2. Add the sheet to `scripts/prepare-media.py` using a **fresh R2 key** (e.g. `<character>-turnaround-lookdev-v1.webp`), export, upload to the R2 bucket configured in `.agents/config/project-production.json` (`deploy.r2_bucket`), and confirm HTTP `200` on `deploy.media_base_url`.
3. Reference the sheet in `apps/web/src/content/characters/<character>.md` and verify locally before opening a PR.

## Common Mistakes

- **Passing 2D ink-lined art directly into Pass 2:** causes the model to copy the dark contour lines verbatim while only swapping typography and labels. Always strip ink lines in Pass 1 first.
- **Over-pushing stylized "cute 3D figurine" keywords:** yields Pixar/vinyl smoothness and wider cheeks instead of Anorien's dusty matte Gothic-doll look-dev finish. Emphasize `matte`, `weathered`, `subsurface blush`, `overcast diffused light`, and `no glossy plastic highlights`.
- **Skipping zoomed label checks:** bag stamps and small serif callouts hide micro-typos (`FOE`, `GLGOMY`, `TUKEDO`) that disappear at thumbnail zoom.
- **Dropping prop details in one view:** models often omit hanging wand charms or badges in the `THREE-QUARTER VIEW` even when they render them correctly in the prop callout. Check every view before accepting.
- **Retrying `HTTP 503` in a loop:** stop cleanly on capacity errors and tell the user when ready to retry.
