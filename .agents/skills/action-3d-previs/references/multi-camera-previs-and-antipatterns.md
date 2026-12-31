# Multi-Camera 3D Previs, Scale Locking & Anti-Patterns

Character-, IP-, and engine-agnostic rules distilled from multi-character AI fight R&D and current 2025/2026 industry previs workflows. Pair this with **`fight-ekonte-director`** (genre grammar + Mode A/B/C previs design, audit & animated diff review), **`sakuga-post-edl`** (post-edit pacing), and **`wan-vace-runpod`** (pose-locked humanoid renders).

---

## 1. Reusable Zero-Cloud Previs Pattern (`.blend` Multi-Camera Pack → Start/End Keyframes → Video Model)

Long single-keyframe `--extend` chains lose 3D space, gravity, and scale after `3–5s`. For **multi-character, weapon, or mismatched-scale combat**, switch to a **short-shot *e-konte* pipeline** anchored by **one local 3D previs scene**:

1. **Block choreography once in a saved `.blend` (or equivalent 3D scene):**
   - Simple primitives/capsules are enough — structural geometry matters, surface detail does not.
   - Animate **true mass and gravity curves**: slow heavy anticipation wind-up → quadratic acceleration drop (`t²`) → `3–5f` grounded contact hold/recoil squash → heavy drag recovery. Use parabolic arcs for jumps (slowest at apex, fastest at launch/landing).
   - Place subtle **world-space scale markers** on the set (e.g., `1.5m` pillar bands) so proportions are mathematically verified before any rendering.
2. **Place `4–5` synchronized directional cameras around the exact same animation:**
   - **`cam_wide_low` (`15–18mm` worm's-eye):** Establishes extreme height ratios and full rigid weapon arcs.
   - **`cam_ots_small` (`24mm` over small fighter looking UP):** Sells awe, threat, and looming overhang.
   - **`cam_ots_titan` (`20mm` high behind titan's shoulder looking DOWN):** Forces unmistakable size hierarchy — nearly impossible for video models to shrink.
   - **`cam_side_profile` (`26–30mm` flat arc):** Proves ground contact, weapon trajectory, and dodge clearance.
   - **`cam_impact_tight` (contact zone only):** Frames **only** one giant landmark (e.g., pauldron, buckle, eye, weapon head) next to the attacker.
3. **Export exact `START_f01.png`, `END_f81.png`, and rough viewport MP4 per camera.**
   - Optionally export `zdepth` and per-character binary masks for `Wan VACE` or compositing.
   - **Never discard the `.blend`** — future cuts reuse the exact same physics from a new camera angle in seconds at zero GPU cost.
4. **Paint matched Start & End keyframes directly over each angle's first and last 3D frames.**
   - Keep layout, screen-side axis, silhouettes, and scale ratio identical to the 3D render; apply art style, lighting, and surface detail.
5. **Render short `3–4s` clips (`Start Frame` + `End Frame` + optional motion MP4).**
   - In the video prompt, use **action verbs describing only what changes** between Start and End frames — do **not** re-describe static layouts or compete with the frames.
   - **Drop raw low-poly MP4s on locked wide/side pairs:** once foot-anchored `START` and `END` already define both poses cleanly, omit the faceted 3D blockout video — passing a large close-up low-poly MP4 can literally leak cone snouts and polygon facets onto the hero for the first `1.0–1.2s`.
   - **Separate dodge and impact beats by `~0.2–0.3s`:** have the small defender visibly plant both feet at the safe landing spot *before* the giant's weapon hits the vacated tile, so the evasion reads cleanly at full speed.
   - Verify motion at low resolution first; upscale/finalize winners directly rather than double-chaining `360p → 720p`.

*(When RunPod / `Wan 2.2 Fun VACE` IS still worth it: frame-exact humanoid martial-arts combos using body-only `OpenPose` where video models drop or approximate specific limbs. For giant-vs-small duels, local 3D previs → Start+End keyframes → video model **is verified better on scale, physics, speed, and cost**: `$0` local previs + `$0` Start/End keyframes + `~$0.07/3s` `360p` proof / `~$0.21/3s` `720p` final — holding constant `4×–6×` scale, rigid weapons, and true hand-drawn impact smear frames with zero RunPod boot or blocky proxy leaks.)*

---

## 2. Locking Extreme Scale Ratios (`4×–6×` Giant vs. Human)

Vague adjectives (*"giant monster"*, *"tiny hero"*) fail — diffusion models treat them as mood words and average both bodies toward equal height.

- **Single Composite Keyframe Law:** Never feed two separate equal-sized `1:1` character reference sheets into a wide 2-shot video call. Paint **one** locked wide keyframe containing both fighters at their true ratio, and pass **only** that composite frame (plus optional motion clip).
- **Hard Anatomical & Architectural Anchors:** Replace *"huge"* with measurable comparisons (*"small fighter's entire height reaches only the titan's knee/mid-shin"*, *"titan's eye matches a doorway"*, *"upper shoulders touch the stone arch crown"*).
- **Atmospheric Depth & Haze:** Veiling a titan's upper torso/shoulders slightly in cool distance haze while keeping the foreground fighter razor-sharp signals enormous physical depth.
- **Avoid "Split-Scale" Medium Shots:** Cutting off the floor and ceiling around waist-up 2-shots destroys the eye's ruler — models immediately equalize headroom and eye-lines.
- **Heavy Physics Verbs Sell Mass:** *"Slow earth-shaking descent"*, *"delayed secondary masonry collapse"*, *"cratering flagstones under immense weight"*, *"heavy dust plumes billowing outward"*. Weightless speed makes a `9m` creature look human-sized.
- **Keep Beat Count Low Per Shot:** Limit each `3–4s` clip to **one primary action + one reaction** (e.g., *slam lands → fighter skids clear*). Packing roar + shatter + leap + blast + flip into one clip warps scale and geometry.

---

## 3. Spatial Continuity & Screen-Direction Rules

Before generating or stitching any combat shot into a larger film:

- **180° Axis Check:** Lock Fighter A on one screen side facing the opponent (e.g., `LEFT facing →` vs. `RIGHT facing ←`) across the whole scene, unless an explicit *mawarikomi* orbital turn crosses the line visibly.
- **Avoid Blind `hflip`:** Horizontally flipping a shot to fix axis errors also flips asymmetrical badges, scars, gauntlets, dominant weapon hands, and shoulder armor. Use flips **only** on symmetrical close-ups or chaotic wide debris cuts with zero readable insignia.
- **Asymmetric Feature Anchors:** Give each fighter unmistakable screen-side cues (*"left side: horned iron pauldron, rigid wooden shaft"*; *"right side: pointed hat, glowing left gauntlet"*) to suppress identity bleed during close exchanges.
- **Environmental & Weather Parity:** Match sky motifs (single moon vs. cloud rift), zero-rain vs. rain mandates, and luminance targets **before** generating clips — mismatched rooms or weather breaks splicing into the main film.

---

## 4. Anti-Patterns Ledger (Verified Failure Modes — Do Not Repeat)

| Anti-Pattern | What Actually Goes Wrong | Verified Fix |
| --- | --- | --- |
| **Long `--extend` chains (`3s → 13s → 23s → 30s`) from one keyframe** | After `3–5s`, scale drifts toward `~2×` equalized duel, rubble loses gravity, limbs/props teleport, and seam freezes appear. | Decompose into short `3–4s` **Start + End keyframe** shots from one saved `.blend` multi-camera rig. |
| **Feeding two equal-sized `1:1` character refs into one wide duel** | Video model averages their visual weight and shrinks a `6×` titan down to `~2.2×` on frame `0`. | Composite **one** locked scale keyframe first; pass only that composite still (no competing equal-sized portraits). |
| **Feeding raw blocky `Z-Depth` directly into `Wan VACE` (no smoothing/polish)** | Flat cube walls and cone snouts leak literally into the rendered anime silhouettes. | Use rounded proxy geometry, or pass the rough 3D blockout straight into a keyframe-locked video model that replaces surface geometry cleanly. |
| **Tiny (`~15%` frame height) masked gray-hole `4-step` inpainting** | With small masks + `cfg=1.0`, `Wan VACE` fills the hole with empty background stone instead of inserting the tiny character. | Use wider tight-framed cuts, `20-step` non-LoRA passes, or a single composite Start/End keyframe instead of tiny hole-patching. |
| **Cold-start choreography inside `--extend`** | Prompting a brand-new complex sequence during extension causes frozen intros, "drift of a drift", and error accumulation. | Generate a fresh shot from its own Start/End keyframes; reserve `--extend` strictly for short continuations of existing momentum. |
| **Rigid weapons described loosely** | Long wooden shafts/spears morph into chains, whips, or duplicate mid-swing. | Always specify *"rigid straight shaft (no chain, no whip, single weapon only)"* in prompts and block rigid straight cylinders in 3D previs. |
| **Equal-height waist-up 2-shots for mismatched fighters** | Eliminates floor/arch scale rulers, turning a cathedral monster into a tall brute. | Alternate wide low/high OTS `6×` shots with macro single-landmark impact close-ups. |
| **Booting cloud GPUs without a 1-line CUDA check** | Some Community multi-GPU/SXM hosts fail with `Error 802` / missing Fabric Manager after you spend minutes pulling `44 GB`. | Run `python3 -c 'import torch; assert torch.cuda.is_available()'` **before** downloading weights; prefer PCIe or Ada FP8 tiers (`L40S`) for FP8 inference. |
| **Blindly cruising at `1.0x–1.3x` in post-edit** | Floaty mid-tempo kills tension even on good animation. | Apply `sakuga-choreographer` EDL contrast: `1.7x–2.65x` whips next to `0.48x–0.72x` brakes, hit-stops, shakes, and sub-bass booms. |
| **Unanchored multi-character prompt dumps** | *"Epic fast fight between A and B with dynamic camera..."* collapses into flailing limb soup and identity swaps. | Enforce **max 1–2 entities + 1 action beat per `3–4s` cut**, with explicit screen-left / screen-right anchors. |
| **Freezing peak splash/debris directly in an `END` keyframe** | Because the video interpolates into a static painted explosion/splash, the splash visibly stalls for the final `0.5–0.8s`. | Paint **`END` frames in the *settled* aftermath state** (ripples, drifting mist, resting weapon), or trim the final hold cleanly in post-edit. |
| **Giant ground-slam `END` frame left upright / wrong weapon side** | A `4×–6×` titan standing straight cannot reach `z=0` near a small fighter without floating/shrinking the weapon, and 1-handed rear-OTS slams drift *behind* the giant's foot. | Verify **real arm + weapon reach in 3D** first: drop the titan into a **deep one-knee lunge + `~45–50°` forward hunch** held through `f81` (never popping back upright!) and use a **two-handed forward slam** directly onto the small fighter's `START` coordinate. |
| **Bust-crop `START` paired with full-body `END` on a fixed camera** | Video model visibly shrinks and slides the giant backward into the courtyard over `0.5s` to morph from cropped bust to full-body kneel — reads as *teleporting*. | **Foot-anchor lock:** match camera distance and keep **both feet planted on the exact same tiles** in `START` and `END`. For ant-sized `6×` fighters, add a **translucent energy/ribbon trail + water reflection stripe** across the dodge arc so movement reads instantly. |
| **Projectile words (`"comet"`, `"orb"`, `"core"`, `"explodes"`, `"rockets"`) on dodge trails** | Triggers the model's energy-blast prior: the dodging character vanishes while their glowing ring detaches into a boomerang orb that loops *back* into the weapon clash. | Never use orb/comet/explosion words for evasion. Require a **100% persistent solid silhouette** moving strictly **away** from impact, a **thin translucent trailing ribbon** strictly from start→landing boots, and **visible landing *before* the weapon strikes**. |
| **Leaving an empty off-hand unmentioned in opening frames** | Video models hallucinate a stray phantom handle/stick/prop inside the empty off-hand on frames `0.00–0.20s` (especially on two-hand weapon grab transitions), even when the `START` image shows an empty hand. | Explicitly lock opening hand state right beside foot-anchoring: *"in the opening frames (`0.0–0.5s`), the off-hand is a completely EMPTY, open hand/claw with spread fingers — holding NO stick, handle, weapon, or prop."* |
| **Passing a large close-up raw low-poly 3D MP4 with `START` + `END` keyframes** | Video models can composite/leak the faceted low-poly proxy mesh (cone snouts, cylinder bracers, blocky shoulders) directly onto the 2D character over `0.0–1.2s` before snapping back to anime at `END`. | Once foot-anchored `START` and `END` already lock both poses cleanly (especially in close side profiles), **drop the raw 3D MP4** and interpolate purely from `START` + `END` (or smooth/shade the proxy heavily before passing it). |
| **Rear-3/4 flank camera overlapping giant's near weapon arm across far shoulder** | 2D image/video editors anchor onto the overlapping silhouette, mirror weapon handedness onto the far arm, and fail to shift the distant small fighter out of the 3D weapon-impact zone. | Replace rear-flank 2-shots with open **low hero-OTS**, **wide establishing**, and **`0.5–1.2s` single-subject/surface inserts** (zero limb overlap across chests!). |
| **Checking painted keyframes by eye alone (skipping 3D edge-wireframe overlay)** | Image models quietly drop both fighters' feet `8–10%` below Blender's groundline (copying closer style refs) or leave a small fighter inside the giant's impact box. | Always superimpose **neon-cyan 3D edge wireframes + exact UV bounding boxes** over every painted still (`Giant`, `Weapon`, `Hero`, `Boot y%`) before approving video spend. |

---

## 5. Multi-Shot Stitching Checklist (Before Inserting Into a Larger Film)

- [ ] **Cast parity:** Does the fight include every character required by the film's plot beats (no missing familiars/allies or missing macguffin props)?
- [ ] **Screen-side axis:** Do hero/villain screen sides match incoming and outgoing shots without an unmotivated `180°` jump?
- [ ] **Weather & sky match:** Same moon/rift, mist density, and rain/no-rain rule as adjacent reels?
- [ ] **State continuity:** Does the opponent's end state (standing / fleeing / kneeling / defeated) match the very next shot of the film?
- [ ] **Palette & line-weight match:** Same luminance floor, saturation, and ink thickness (no `360p` thick-outline pop against `720p` fine ink)?

---

## 6. Smooth 3D Video Refs vs. Low-Poly `START/END` Blocking (ROI Rule)

When deciding whether to invest in higher-detail 3D character models for direct **video-to-video restyle** (e.g., Blender/Unreal playblasts or mocap from Mixamo/Cascadeur fed into Seedance, Kling, Omni, or Wan VACE):

- **Smooth silhouettes matter — AAA textures do not:** Video models already invent fine ink, cloth folds, facial acting, and lighting. What breaks raw 3D video refs is **flat low-poly facets** (cone snouts, blocky calves, cylinder bracers) leaking into 2D ink — *not* missing skin pores or hair strands. Clean SubSurf / auto-rigged base meshes (e.g., image-to-3D meshes cleaned up with Rigify/Mixamo/AccuRIG) shaded in **flat high-contrast cel colors** (or paired with Depth/Outline passes) give ~95% of the benefit at minimal effort.
- **Stick with `$0` blocky `.blend` → painted `START`/`END` stills** for **locked static `3–4s` cuts** — painted keyframes deliver crisper 2D ink and avoid proxy leaks without rigging overhead.
- **Upgrade to smooth rigged 3D video refs when you need:**
  1. **Continuous moving or orbiting cameras** (`START`/`END` stills alone drift in mid-shot perspective),
  2. **Complex mid-shot 3D spins or tight lateral clashes** (where overlapping limbs trigger mirrored arms or morphs between stills), or
  3. **Multi-episode cast reuse** across 5+ fights (amortizing one clean rig + mocap workflow).
- **Motion still beats mesh count:** A smooth high-res model with stiff keyframes still yields stiff animation — always pair upgraded rigs with proper anticipation, weight arcs, and secondary follow-through (or Cascadeur/mocap curves).

---

## 6. Cloud GPU Offload & Zero-GPU 3D Reconstruction Checklist

`VACE` itself is a **2D consumer** — saving only `ctrl_depth`, `ctrl_pose` MP4, and `Pass 1`/`Pass 2` still traps you in 2D (rotating into close-in shots breaks occluded anatomy). Before terminating **any** cloud GPU pod, pull these sidecars (`~15–30s` extra, `<$0.01` on mid-tier FP8 GPUs):

| Category | What to Export | Typical Size | What It Unlocks Offline (`$0` CPU) |
| --- | --- | :---: | --- |
| **True 3D skeleton** *(if starting from real RGB video)* | Run **GVHMR / WHAM / 4D-Humans** on the *original RGB video* → **`.bvh` / `.fbx` / SMPL `.npz`** + estimated **camera JSON** | `0.5–5 MB` | Open in local Blender forever; fix bad kicks/wrists, shoot unlimited close-in, OTS, and side-profile cameras, swap characters. |
| **Raw numeric 2D controls** | **`dwpose_keypoints.json`** (`x,y,conf` per frame) alongside `ctrl_pose_*.mp4` and `ctrl_depth_*.mp4` | `0.2–2 MB` | Edit stick limbs or delete background bystanders cleanly without re-running detection; `ctrl_depth` unlocks 2D fog, parallax, and relighting. |
| **Per-subject alpha masks** | `mask_hero.mp4`, `mask_boss.mp4` (grayscale/binary matte) | `0.5–3 MB` | Composite light ribbons, explosions, or new backgrounds strictly *behind* or *in front of* fighters locally. |
| **Clean visual plates** | Raw **ungraded, high-bitrate (`CRF ≤ 16`)** `Pass 1`/`Pass 2` + empty **BG plate** + exact `START`/`END` `.png` frames | `10–40 MB` | Re-cut, speed-ramp, grade, or feed into future video edits without baked-in letterboxes, subs, or compression mush. |
| **Exact workflow recipe** | Exported **ComfyUI API JSON** + manifest (seeds, LoRA weights, model filenames/hashes, exact FPS/resolution) | `<50 KB` | Re-render any single tweaked shot identically months later. |
| **Unmixed audio stems** | Raw SFX, VO/TTS, score WAVs, and `.srt` saved separately | `5–20 MB` | Re-time hit-stops and sub-drops without losing clean SFX or music. |

*(Starting from local 3D blocking instead of stock video? Keep the master `.blend` — you already own clean multi-camera 3D at `$0`.)*

---

## 7. Humanoid Kick Biomechanics & Multi-Angle 3D Hand-Blocking (Reusable Pattern)

2D pose extractors (`DWPose` / `OpenPose`) systematically break on **aerial rotations and spinning kicks** — dropping left/right depth ordering so legs swap like 2D paper dolls mid-air, sagging knees on high kicks, and losing grounded weight on landings. For short `3–4s` hero combos, hand-blocking **`10–13` keyframes in Blender** (`~20s` CPU Workbench render, `$0`) fixes every defect and yields unlimited wide + close-in cameras:

1. **Color-code limbs asymmetrically:** Paint **RIGHT = warm (e.g., amber)**, **LEFT = cool (e.g., cyan)**, plus a sharp front-face marker (glasses/visor bar) and trailing cape/prop proxy. Depth ordering during `180°–360°` spins reads unambiguously from every camera.
2. **Use canonical body ratios before keying:** Match the character's exact head-height ratio (e.g., `~1.5m`, `7.25` heads, `52%` legs, `1:1` thigh:shin) and place an off-axis height ruler (`0.75m` / `1.50m` bands) + `1m` floor grid.
3. **5-beat kick timing template (`24 fps`, `~3.4s / 81f`):**
   - **Spring-coil duck (`f01–f08`):** Hips drop `~25%` (`pelvis ~0.59m`), knees bent forward, chin tucked behind guard fists.
   - **Pivot + high chamber (`f09–f15`):** Standing foot pivots open (`~25–35°`), kicking knee drives high above hip *before* extending.
   - **Kick apex + `2f` hold (`f23–f24`):** Knee locks straight (`~4°–6°`), heel flexed, **torso counter-leans back** (`~16°–22°`) for authentic mass/balance, **opposite arm whips down-back** for torque. Always pull back through a high **recoil chamber (`f29`)** — never drop a limp straight leg.
   - **Jump-switch / 3D spin (`f35–f54`):** Load hips deep (`f35`) → launch with knee drive (`f42`) → rotate pelvis cleanly in true `(x, y, z)` (`f48`) → fire opposite-leg apex kick (`f53–f54`) with rear leg tucked tight underneath (**zero** limb clipping).
   - **Split-stance absorb (`f69–f81`):** Lead foot touches first → squash deep (`~f73`) → recover into balanced combat guard (`f81`).
4. **Always print world-space kinematics assertions after keying:** Log `pelvis (x, z)`, `head_z`, `R_ankle (x, z)`, `L_ankle (x, z)`, and `fwd = pelvis.x - ankle.x` at key frames. That catches flipped Euler right-hand signs (e.g., kicking backward behind the torso) and floating rear boots (`ankle_z > 0.08m`) in 1 second before painting a single keyframe.
5. **Pair close-in cameras with wide proofs:** Alongside `cam_wide_side` (full arc + ruler), place `cam_close_kick_low` (`~30mm`, `z≈0.5m` looking up past the kicking boot) and `cam_cu_face` (`44–50mm` tracking the head for razor-sharp glasses/expression shots with zero background scale clash).
6. **Drop raw low-poly MP4s on close-up video renders:** Use the `.blend` frames to paint locked `START`/`KEY`/`END` keyframes, then follow Section 1 (omit faceted proxy MP4s when `START`/`END` already lock the pose cleanly).
