---
name: froud-storybook-watercolor
description: >-
  Renders dark-fantasy key art, illustrations, and desktop wallpapers in the
  haunting nocturnal watercolor, gouache, and colored-pencil style anchored to
  Monday & Anorien — Starlight & Dragon Flame II (Watercolor edition), blending
  muted desaturated earth/slate washes, smoky wet-on-wet mist banks, ultra-fine
  graphite/sepia contours, pale porcelain faces with rosy-umber under-eye
  hollows, and luminous warm amber candle/lantern focal glow. Use when matching
  the Brian Froud-inspired storybook watercolor style instead of heavy black
  comic inkwork.
---

# Froud Storybook Watercolor

## Overview

Captures the **nocturnal dark-folklore watercolor, gouache, and colored-pencil** style established in `2026-12-26_monday-and-anorien_starlight-dragon_brian-froud-2k.jpg` (`characters/concept/monday-and-anorien-starlight-dragon-froud.webp`) — closer to vintage *Dark Crystal* / *Labyrinth* plates and *Sleepy Hollow* / *Corpse Bride* matte paintings than inked comic-book panels.

## Primary Style Anchor

Always pass the Watercolor plate **first** (`Image 1`) so the model inherits soft colored-pencil/wash edgework rather than cloning heavy black comic outlines from a layout reference:

- **Bundled style anchor:** [assets/froud-watercolor-anchor.webp](./assets/froud-watercolor-anchor.webp) *(self-contained inside this skill so it works without external R2/Drive access)*.
- **Project archive (optional):** if you store higher-resolution masters locally, check `.agents/local/paths.local.json` (`local_media_archive`, gitignored) or `sources/ai-art/`.

## Style Hallmarks (Target Specification)

1. **No heavy black comic ink outlines:** Contours are whisper-fine, soft, broken **sepia, charcoal-graphite, and colored-pencil lines** that dissolve into surrounding washes and fog. Avoid thick comic penwork or bold ink crosshatching.
2. **Smoky wet-on-wet atmospheric mist:** Layers of desaturated olive-ochre, sage-moss, soot-indigo, and umber mist banks swallow background stone, roots, spires, and giant figures softly so foreground silhouettes emerge organically from vapor.
3. **Exquisite pale porcelain-watercolor faces:** Desaturated cool-ivory skin with delicate **rosy-umber / dusty-plum under-eye hollows**, tired tear-trough blush, soft redness at nose tips and knuckles, wistful deadpan gaze, and fine wispy hair strands breaking the hat silhouette (no simplified flat anime/cartoon eyes).
4. **Restrained nocturnal earth-and-slate palette:**
   - **Velvet night darks:** `#121417` soot charcoal-indigo, `#232829` smoky pine-slate
   - **Atmosphere & moss:** `#3D4538` muted olive-sage, `#595645` weathered lichen-ochre, `#7A6B52` dusty raw umber
   - **Costume/props:** `#5B2326` dried oxblood plaid (or charcoal-olive `#2A2C2A`), `#B7A98F` porous calcified bone
   - **Luminous focal accents:** `#E8A849` warm amber-gold candle/lantern core (`2000K` soft bloom), `#C87E36` warm glowing amber button rim, `#6E5882` muted dusty-violet button glaze (never loud plastic neon).
5. **Organic folklore craft & weathered patina:** Porous bone, antler-like lichen, bracket fungi, twisted gnarled roots, matted pilled wool/knitwear, worn leather, and satin-matte X-stitched buttons catching soft warm rim reflections rather than glossy vector highlights.
6. **Subtle Tim Burton blend option:** When the user asks for *"more Tim Burton"*, push elongated crooked Victorian spires, bent wrought-iron spirals, gaunt twisted bare branches, sharper moody chiaroscuro, and slightly taller gothic silhouettes **while keeping the soft pencil/watercolor edge discipline** (never slipping back into heavy black comic ink!).
7. **Stealth creator mark (`e2`):** Etch a quiet, faint `e2` into weathered stone, rock shadow, moss, or glass condensation (per `lore/.agents/rules/media-and-3d.md`), never as a corner watermark.

## Workflow (Anti-Comic-Ink Recipe)

### 1. Drop inked comic drafts before final paint (critical!)
Image models clone heavy black ink outlines even when an inked storyboard is passed only as `Image 2` ("staging only"). For authentic `starlight-dragon_brian-froud-2k.jpg` finish:
- **`Image 1` (PRIMARY STYLE, FACE, MIST, BRUSHWORK & PALETTE ANCHOR):** `./assets/froud-watercolor-anchor.webp`
- **`Image 2` (OPTIONAL COSTUME / IDENTITY REFERENCE):** lean JPEG turnaround sheet (e.g. `<character>_turnaround_2k.jpg`) to stay under `gemini-api`'s 20 MB inline base64 limit.
- **Describe the final scene layout in text** instead of feeding a heavy black-ink draft! (Only use a comic draft if it has already been stripped of black ink lines.)

### 2. Prompt template (`gemini-api image` / `gemini-nano-banana-3`)

```text
Paint a breathtaking <ASPECT_RATIO> widescreen dark-fantasy illustration in the
EXACT traditional watercolor, gouache, and fine colored-pencil style of Image 1
(NOT heavy black comic ink!).

Reference roles:
- IMAGE 1 (PRIMARY STYLE, PALETTE, MIST, SKIN & BRUSHWORK ANCHOR):
  match Image 1's whisper-fine sepia/graphite contours, smoky wet-on-wet olive,
  umber, sage, and soot-indigo mist banks, pale porcelain-watercolor faces with
  delicate rosy-umber/plum under-eye hollows, matte weathered knit/felt/bone
  textures, luminous warm amber candle/lantern glow, and museum-plate cotton-rag
  paper tooth.
- IMAGE 2 (STAGING & COMPOSITION ONLY — discard its thick black comic outlines!):
  translate this scene's layout, camera angle, character blocking, and props
  completely into Image 1's soft painterly dark-folklore watercolor medium:
  <SCENE_DESCRIPTION>
- IMAGE 3 (COSTUME & IDENTITY): <CHARACTER_CANON_NOTES>

Optional Tim Burton blend (if requested):
- Weave in elongated crooked gothic silhouettes, bent spiral wrought iron,
  twisted spindly bare branches, deeper chiaroscuro soot-indigo shadows, and
  uncanny cute-creepy doll charm — keeping Image 1's soft colored-pencil and
  watercolor edge discipline (zero thick black comic-book outlines!).

Explicit exclusions:
- NO heavy black comic ink outlines, NO thick comic crosshatching, NO cartoon
  or anime flat eyes, NO plastic CGI sheen, NO neon glow, NO bright glaring
  white, NO pure #000000 crushed blacks, NO title text or watermarks.
```

### 3. Generation & QA Checklist
1. Render at 2K (`--image-size 2K --output-mime-type image/png`).
2. Inspect at 100% zoom alongside `2026-12-26_monday-and-anorien_starlight-dragon_brian-froud-2k.jpg`:
   - Soft sepia/graphite edges dissolve naturally into mist (no thick black comic borders!).
   - Faces show delicate watercolor/pencil modeling and rosy-umber under-eye hollows rather than cartoon linework.
   - Familiar count is exact (no duplicate cat on hat and floor/shoulder!).
   - Button eyes read as rich matte/satin stitched enamel catching warm lantern light, matching canon colors.
   - Prop text (`KIBBLES FOR KOPI`) spelled accurately or flagged cleanly.
   - Desktop wallpapers (`16:9`): keep left ~22% quiet low-contrast mist/shadow and `~80%` of pixels `≤ 50%` luminance; upscale cleanly to `3840×2160` (`LANCZOS` + light `UnsharpMask`).
3. Do not upload to Drive/R2 or edit repo files until the user approves the preview (use fresh `-v2`/`-v3` R2 keys when publishing).

## Common Mistakes

- **Putting an inked storyboard as `Image 1`:** causes the output to stay a tinted comic panel instead of Image 1's soft smoky watercolor/colored-pencil finish. Always put `starlight-dragon_brian-froud-2k.jpg` as `Image 1`.
- **Adding "crowquill iron-gall crosshatching" to prompts:** pushes models straight back into heavy black comic lineart. Ask for `whisper-fine sepia/graphite colored-pencil lines dissolving into wet-on-wet watercolor and opaque gouache washes` instead.
- **Exceeding the 20 MB CLI inline budget:** pass lean JPEG (`q=92`) references instead of multiple 8–10 MB lossless PNGs.
- **Forgetting to strip hallucinated bottom title text:** movie-wallpaper prompts occasionally stamp a title across dark water or fog; explicitly forbid title text and inspect the bottom edge at 100%.
