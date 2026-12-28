---
name: pillow-edit-anchoring-fix
description: >-
  Breaks image-to-image edit anchoring (where Gemini Nano Banana 3 returns
  nearly identical pixels on resize, reposition, or small-prop edits) by making
  a fast, rough Pillow cut/scale/paste or erase guide first, followed by a
  single cleanup and seam-blend pass. Use whenever a prompt-only image edit
  ignores scale, position, prop-removal, or minor local changes.
---

# Pillow Edit-Anchoring Fix

## Why Prompt-Only Edits Stall

When editing an existing image with `gemini-nano-banana-3` (or similar multimodal image models), passing the original frame as `Image 1` with a text-only change like *"make Monday 25% taller"*, *"remove the extra object"*, or *"shift the fence picket"* often hits **edit anchoring** (the model clings tightly to `Image 1`'s exact pixel layout and implicit context caching, returning a nearly identical frame with only a few shifted pixels).

## Core Pattern (2 Steps)

1. **Physically change the pixels first with Pillow** (do not try to make it pretty):
   - **Scale / resize a character:** Crop the subject's bounding box, resize via `Image.Resampling.LANCZOS` (e.g., `1.28×`), anchor at the ground plane (boots/feet on the same floor depth line), and paste straight onto the background. Leave raw rectangular edges alone.
   - **Remove / relocate a prop:** Paint over the spot with a rough local color patch / neighbor crop, or paste the prop at its new target coordinates.
   - **Small pixel fixes (text typo, fence picket, mark blend):** Patch directly in Pillow before sending the cleanup pass.
   - **Never draw bright red arrows, boxes, or annotation labels** on the guide image; the model often repaints them into the final artwork.
2. **Run ONE Nano Banana 3 cleanup pass** passing the rough Pillow guide as **`Image 1`**, plus style/proportion references (`Image 2`, `Image 3` if helpful):
   - State explicitly: *"Clean up and seamlessly repaint Image 1 (a rough cut-and-paste guide). KEEP [subject] at this new size/position — DO NOT shrink/revert it back!"*
   - Ask to blend the rectangular paste seams back into surrounding background textures, fix broken limbs/props overlapping the seam, and preserve exact unchanged text/identity locks elsewhere in the frame.
   - **Watch the `20 MB` inline base64 CLI budget:** if combining multiple 2K PNG model sheets exceeds 20 MB in `gemini-api image -i`, swap secondary turnaround references to `.jpg` siblings (or upload once with `gemini-api files upload`).

## Minimal Python Template

```python
from pathlib import Path
from PIL import Image

src = Path("scene_v2.jpeg")
guide = Path("scene_guide.jpg")

with Image.open(src) as im:
    w, h = im.size
    # Crop subject box (normalized coords tuned per frame)
    box = (int(w * 0.268), int(h * 0.365), int(w * 0.422), int(h * 0.858))
    crop = im.crop(box)

    scale = 1.28
    nw, nh = round(crop.width * scale), round(crop.height * scale)
    big = crop.resize((nw, nh), Image.Resampling.LANCZOS)

    # Anchor bottom-center so boots stay on the original floor depth line
    out = im.copy()
    paste_x = int(w * 0.270) - (nw - crop.width) // 2
    paste_y = int(h * 0.865) - nh
    out.paste(big, (paste_x, paste_y))
    out.save(guide, "JPEG", quality=92)
```

Follow with one `gemini-api image` call:

```sh
gemini-api image \
  "Clean up and seamlessly repaint Image 1 (rough cut-and-paste scale guide). KEEP the subject at this new enlarged height; DO NOT shrink back down. Blend rectangular paste seams seamlessly into background walls, floor, and overlapping props. Preserve all unchanged text, identity details, and lighting." \
  -m gemini-nano-banana-3 \
  -i scene_guide.jpg \
  -i scale_reference.jpg \
  --aspect-ratio 16:9 --image-size 2K \
  --output-mime-type image/jpeg --out scene_v4.jpeg
```

## Proven Case Study (*Curfew on Cobblestone Street*, Scene 5)

- **Problem:** In `S5 v2`, Monday stood too short next to `3.2m` Giant Horlicks (head near belly/lower chest instead of collar/upper chest).
- **Prompt-only retry (`S5 v3`):** Returned nearly identical pixels (`~3px` hat nudge only), failing to resize Monday against the attic window and wall.
- **Pillow + 1-pass cleanup (`S5 v4`):** Cropped Monday (`419×754` on `2720×1530`), scaled `1.28×` (`536×965`), pasted anchored at the floorboards (`676, 358`), and ran 1 cleanup pass. Result blended wallpaper, window silhouette, floorboards, and crowbar with zero visible seams, fixed Monday's wand aim cleanly leftward, and preserved exact `ROYAL TREASURY LEDGER` and `CARGO / ROYAL TREASURY / CONFISCATED` lettering.
- **Takeaway:** One 10-line Pillow script beats 3–5 prompt retries.
