# Multi-Camera 3D Previs, Scale Locking & Anti-Patterns

Character-, IP-, and engine-agnostic rules distilled from multi-character AI fight R&D and current 2025/2026 industry previs workflows. Pair this with [sakuga-choreographer.md](./sakuga-choreographer.md) for post-edit pacing and [control-extraction-and-vace.md](./control-extraction-and-vace.md) for pose-locked humanoid renders.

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

---

## 5. Multi-Shot Stitching Checklist (Before Inserting Into a Larger Film)

- [ ] **Cast parity:** Does the fight include every character required by the film's plot beats (no missing familiars/allies or missing macguffin props)?
- [ ] **Screen-side axis:** Do hero/villain screen sides match incoming and outgoing shots without an unmotivated `180°` jump?
- [ ] **Weather & sky match:** Same moon/rift, mist density, and rain/no-rain rule as adjacent reels?
- [ ] **State continuity:** Does the opponent's end state (standing / fleeing / kneeling / defeated) match the very next shot of the film?
- [ ] **Palette & line-weight match:** Same luminance floor, saturation, and ink thickness (no `360p` thick-outline pop against `720p` fine ink)?
