# Control Extraction & `Wan 2.2 Fun VACE` Rules

## 1. Clean Single-View Reference Prep (`Comfy-Org` Requirement)

`WanVaceToVideo` expects **one** clean silhouette on a **solid-colored background** — multi-panel turnaround sheets bleed grid lines, text labels, and extra views straight into the animation.

1. Crop **one** dynamic panel (e.g., `3/4 ACTION` with key props visible) to `1024x1024`.
2. Erase any neighbor specks from adjacent panels.
3. BFS flood-clean faint background grid/paper variations to one flat hex color (e.g., `#292B37` for dark gothic anime).
4. Audit the source panel for drift against canon *before* rendering (e.g., `Monday v9` `3/4 ACTION` had taller laced boots than `FRONT VIEW`, which carried an older hanging doll charm).

Use `pillow-edit-anchoring-fix` for surgical pixel cleanup.

## 2. Control-Clip Rules (`4n+1` Frames, Pillar-Free, Even Size)

- **Frame count:** Wan 2.2 requires `4n+1` frames (`49f @ 16 fps` = `3.06s`, or **`81f @ 24 fps` = `3.375s`**).
- **Audio:** Always strip (`-an`). Wan VACE outputs silence.
- **Resolution:** `832x480` (both dimensions divisible by `16` and `2`).
- **Speed ramp:** Ramp real studio martial arts `1.40x-2.10x` to hit anime velocity (`Pexels 7045154` ramped `1.40x` fit dodge + axe kick + crescent + `360°` spin kick inside `81f @ 24 fps`).
- **Foreground distractor crop:** **Visually inspect control frames before diffusion!** A `30px` white foreground pillar on the far right edge of `Pexels 7045154` forced `Depth Anything V2` to map `white = pillar`, crushing the fighter to `#282828` on `#0A0A0A` for half the clip. Cropping `crop=1280:738:0:170` restored `10/10` depth on all `81/81` frames.

## 3. Preprocessor Traps & Fixes

| Trap | Failure | Mandatory Fix |
| --- | --- | --- |
| `DepthAnythingV2Preprocessor(resolution=512)` on `832x480` | Emits `887x512` -> `SaveVideo` `libx264` crash (odd width) | Always chain `ImageScale(lanczos, 832, 480, crop="disabled")` before `CreateVideo` -> `SaveVideo`. |
| `detect_hand="enable"`, `detect_face="enable"` | Took `213s` on `81f` with little benefit for wide action shots | Use body-only: `detect_body="enable"`, `detect_hand="disable"`, `detect_face="disable"`. |
| `OpenposePreprocessor` misses sky-high kick leg | Dropped kicking leg at `00:01.33` and inverted knee at `00:02.67` | Still usable — `Wan 2.2 Fun VACE` infers missing beats from temporal neighbors. Visually inspect anyway! |

## 4. The `OpenPose` vs. `Depth` Mismatch Law

| Signal | Motion Lock | Mismatched ID (`male -> slender witch`) | When to Use |
| --- | :---: | :---: | --- |
| **`OpenPose` (body-only)** | `3.5-4/5` | **`4.8-5/5`** (zero body-volume bias!) | **DEFAULT whenever source proportions/gender/hat differ from target character.** |
| **`Depth Anything V2`** | **`5/5`** | `1/5` (`4-step`) / `3/5` (`20-step`) | **ONLY** when source silhouette matches target (same gender/build/headgear) — e.g., female actor or matched Mixamo rig. Never feed mismatched `Depth` into Omni V2V. |

## 5. `LightX2V` 4-Step vs. Full 20-Step Tradeoff

| Config | Time (`A100`) | Cost (`$2.19/hr`) | Tradeoff |
| --- | ---: | ---: | --- |
| **`LightX2V` 4-step (`cfg=1.0`, `strength=0.80-1.0`)** | `84-103s` | **`$0.05-$0.06`** | Fast seed, framing, and VFX scouting (`EXP-05` hit crispest glasses + magenta punch trail). **Tax:** translucent cloak smear on high-speed spins. |
| **Full 20 steps (NO LoRA, `cfg=3.5`, `split=10`)** | `472s` | **`$0.29`** | **Production winner (`EXP-04`).** Eliminates translucent cloak smear, restores crisp *Castlevania* ink & moonlit mist. |

## 6. Native `Wan 2.2 Fun VACE` Wiring (No `WanVideoWrapper` Needed)

Verified on ComfyUI `v0.30.0` (exact API templates in `assets/`):

```text
UNETLoader (high_noise_14B_fp8) -> [opt LightX2V high] -> ModelSamplingSD3(shift=8.0) -> KSamplerAdvanced(0..split, return_leftover=enable)
UNETLoader (low_noise_14B_fp8)  -> [opt LightX2V low]  -> ModelSamplingSD3(shift=8.0) -> KSamplerAdvanced(split..steps, add_noise=disable)
CLIPLoader (umt5_xxl_fp8, type="wan") -> CLIPTextEncode (pos + neg)
VAELoader (wan_2.1_vae.safetensors)
LoadImage (clean single-view ref) + GetVideoComponents (control MP4) -> WanVaceToVideo(width=832, height=480, length=81, strength=1.0)
KSamplerAdvanced(low) -> TrimVideoLatent(trim_amount=[WanVaceToVideo, 3]) -> VAEDecode -> CreateVideo(fps=24) -> SaveVideo
```

### Prompt Rules for Sharp Gothic Anime (`EXP-04`)
- Lead with explicit studio ink language (*"razor-sharp thick black ink outlines, hard angular cel-shaded shadows, crisp hand-drawn hatching"*).
- Name every invariant character detail explicitly (hat + simple block brass `M`, short straight black bob, round wire glasses, untucked plaid shirt, cloak, striped thigh-highs, boots, hip armillary sphere).
- Negative prompt must explicitly block: `soft watercolor, Miyazaki, Studio Ghibli, pastel haze, chibi, 3D CGI, model sheet grid, multiple panels, labels, missing glasses, long wavy hair, plain black dress, static frame, flickering`.
