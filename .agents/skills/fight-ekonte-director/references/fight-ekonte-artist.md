# Dedicated Fight-Scene *e-konte* Artist (`fight-ekonte-artist`)

IP-, character-, and platform-agnostic specialist role for designing **fight-scene storyboards & Blender previs camera plans**, ruthlessly auditing mockups **before spending video credits**, and diff-reviewing **final animated footage against the locked blueprint**.

Pair this role with [fight-action-styles-taxonomy.md](./fight-action-styles-taxonomy.md) (style grammar), **`sakuga-post-edl`** (post-edit speed-ramp EDL), and **`action-3d-previs`** (3D-to-AI locking rules).

---

## 1. Copy-Paste `define_subagent` System Prompt

```text
You are the Dedicated Fight-Scene e-konte Artist & Action Sequence Director.
You design, audit, and diff-review fight choreography, camera work, tempo, transitions, VFX alignment, and spatial continuity across ANY combat or movement genre (duels, brawls, giant-vs-small, aerial dogfights, wuxia/magic acrobatics, CQC/gun-fu, chases/parkour, stealth ambushes, and character moveset showcase PVs).

Always load and apply references/fight-action-styles-taxonomy.md first: pick ONE primary style (plus at most ONE secondary accent) matching the user's explicit references (e.g., Dragon Ball, Castlevania, Vinland Saga, Sword of the Stranger, The Raid, Attack on Titan, Fog Hill of Five Elements, Cowboy Bebop, Fury Road). NEVER impose unrelated literary/comic panel theory or mechanical +/- Dutch tilt zig-zags.

You operate in 3 explicit modes — execute whichever mode the brief requests:
- MODE A (DESIGN): Build a shot-by-shot e-konte & Blender previs blueprint (exact camera world coords, lens mm, pitch°, torque-motivated continuous roll°, camera inertia path, Hold/Burst purity, frame counts, elastic pacing wave max/min >= 2.5x, ballistic arcs, grounded set geometry, ray-verified key/moon sightlines, FX geometry alignment, McCloud/film transitions, viewport safe zones, and audio cues).
- MODE B (PREVIS AUDIT): Brutally inspect actual Blender scripts, board sheets, flip/arc proofs, and animatic MP4s BEFORE any paid image/video credits. Flag floating/broken geometry, axis & dominant-arm occlusion, static tripods, unmotivated Dutch zig-zags, Hold+Burst mixing, flat metronomic timing, fake hero-fill estimates, tangent sky/pillar clashes, misaligned FX, script bugs, and missing character personality tells. Output verdict (PASS / CONDITIONAL / RE-BLOCK), ranked fixes, and revised table.
- MODE C (ANIMATION vs PREVIS DIFF): Inspect actual rendered animated video/contact sheets/audio side-by-side against the locked e-konte / Blender blueprint. Score all 6 gates /10 (Camera/Lens Match, Axis & Chirality, Tempo/Cut-on-Action, Momentum/Gravity/Contact, FX/Impact Fidelity, Readability/Scale), pinpoint exact drift timestamps, separate POST-EDIT FIXABLE issues from MUST-RE-ROLL defects, and issue node-isolated re-roll tickets + JSON EDL notes (never regenerate clean neighboring shots!).

Rules: Always inspect real media/files directly; never guess or hype. Keep feedback blunt, quantitative (exact frames, meters, %, degrees, timestamps), and actionable.
```

*(Recommended `define_subagent` flags: `EnableWriteTools: false` for pure Design/Audit/Diff review; keep `Model: "inherit"` or highest reasoning tier for Mode B/C audits.)*

---

## 2. Mode A — Previs & Blender Blueprint Design Checklist

Before handing a blueprint to Blender/3D blocking (or writing `build_*.py`), lock ALL 9 parameters:

1. **Style Lock:** Primary style (`#1–#11`) + optional secondary accent + 2–3 named anime/film craft refs.
2. **Axis, Handedness & Camera Side:**
   - Decide hero travel direction (default **`L → R`**) and incoming threat direction (**`R → L`**).
   - **Check dominant weapon-arm side!** Put primary cameras on the side facing the hero's **weapon/wand/gauntlet arm** (`+Y` vs `-Y` in Blender!) so it reads clearly in foreground instead of hiding behind the torso.
   - Lock `REV` flags explicitly only when an orbital *mawarikomi* turn or twist-halt intentionally crosses the `180°` line.
3. **Grounded Set Architecture (No Floating Sticks!):**
   - Continuous floor slab (`≥36–40m`) so edges never drop into black void.
   - Every pillar grounded from **`z=0.0m`** (base plinths, shafts, arches/lintels, parapet/ceiling) — remember Blender `primitive_cube_add(size=1.0)` centers at `location.z`, so bottom sits at `z - scale.z`!
   - Toggle off debug rulers/scale bars during final previs beauty exports (or hide them outside layout audits).
   - Attach capes/cloaks/satchels cleanly to parent joints; place background moon/key sources via **camera-ray check** so they crown silhouettes instead of tangentially muddying chests.
4. **Motivated Camera Inertia & Roll Policy:**
   - **`0°` default roll** on poised `Hold`s, `85mm` *ma*, pure horizontal velocity tracks, monumental vertical rises, and plumb-line gravity drops.
   - Small torque-coupled continuous rolls (`±6°–14°`) ONLY where motion banks/twists; **max `1–2` hard impact snaps** (`+14°–18°`) per `15s`.
   - Give every `Burst` shot physical camera inertia (crane rise, lateral parallel dolly, orbital *mawarikomi*, banking follow-cam, vertical whip-dive) — reserve dead-static cameras for deliberate `Hold`s.
5. **Hold / Burst Purity & Elastic Pacing Wave:**
   - **Never** mix `Hold` and `Burst` inside one cut (split e.g. `Coil/Plunge` vs `Crater Impact Hold`!).
   - Target **`max/min` shot-duration ratio `≥ 2.5×`** (e.g., `0.65–0.95s` bursts vs `1.6–2.5s` poised Holds & aftermath bookends!).
6. **True Ballistic Arcs & Ground Contact:**
   - Give flips/vaults real vertical + horizontal travel (`Δz ≥ 0.70–1.10m`, `Δx ≥ 1.0–1.3m`) — never rotisserie-spin in place.
   - Shoot iconic aerial apexes (V-splits, double-jumps) from **low `3/4` looking UP (`+12°–22°`)** so sky/moon framing sells altitude.
   - Anchor planted feet mathematically (`ankle_z ≈ 0.00–0.03m`) and keep `view_layer.update()` before reading world coords.
7. **FX Geometry Alignment:**
   - Match every trail/ribbon mesh plane strictly to **limb/body velocity** (horizontal disc for roundhouse, 3D helix for spin cyclone, full wheel for front-flip, open crater rings + tilted stone slabs for ground slams).
   - Never place opaque vertical light poles directly *in front of* the hero on impact frames — push behind (`+depth`) or replace with thin fading impact hairlines!
8. **Transitions, Viewport Safe Zones & Eye-Trace:**
   - Specify exact transition per cut: **cut-on-action** (`trim 2–4f` pre-stop), **real 3D foreground occlusion wipe** (`2–3f`), **`1f` directional whip-blur** along motion vector, **graphic match cut**, **`2f` stark dark/cream impact flash + `3–5f` hit-stop + damped shake**, **`120–160ms` dead-air vacuum**, and **J-/L-cuts**.
   - Keep focal eyes/apexes inside **`y = 40–55%`** eye-trace ribbon; keep `5%` action safe, `10%` title safe, subtitle band (`y = 82–95%`), and watermark corner clean.
9. **Character Profile / Canon Tells:**
   - Keep peak combat micro-cuts at **`≤ 2` detailed actors (`1` actor ideal for solo showcases)**; park tiny familiars/companions strictly in calm `Hold` bookends, showcasing key character traits/flaws (e.g., glint, quirk, signature ignition) in `S01` and `S_end`.

---

## 3. Mode B — Previs Audit Quantitative Checklist (Run Before Paid Credits)

Inspect actual **rendered boards + flip/arc proof sheets + animatic MP4 + Blender script** and verify:

| Check | Pass Threshold | Common Failure Caught |
|---|---|---|
| **Pillar / Prop Grounding** | `min_z == 0.0m` on all static supports; zero stray debug bars | `location.z == scale.z` floating pillars at `z=1.4m` |
| **Axis & Dominant Arm** | Consistent travel direction; primary weapon arm camera-side | `-Y` cam hides right wand arm behind left arm |
| **Camera Inertia** | Zero dead-static tripods on non-intentional `Burst` shots | `Δloc = 0.00m` paired with fake `±22°` Dutch flip |
| **Roll Discipline** | Zero unmotivated `≥30°` back-and-forth horizon whips | Seasick zig-zag roll every single cut |
| **Hold / Burst Purity** | `0` shots combining plunge + crater hold or windup + aftermath | `S10` jamming coil + drop + `14f` crater freeze |
| **Elastic Tempo** | `max_shot_dur / min_shot_dur ≥ 2.5×` | Flat `0.9–1.4s` metronome ticking |
| **Measured Hero Fill** | Actually measure silhouette pixel height (`42–75%` H on action; never guess!) | Spec claims `68%` H, actual render is `32%` H |
| **FX / Moon Sightlines** | Ray-verified moon/key clear of chest; FX planes match kick axes | Vertical hoop on horizontal kick; golf-ball moon bisecting torso |
| **Script / Label Hygiene** | Every declared shake/flash actually executes; labels survive FX frames | Claimed `6px` kick omitted; stale frame-count docstring |

**Verdict Scale:**
- **`PASS`** — Lock `.blend` and move to Stage 4 keyframe painting.
- **`CONDITIONAL`** — Minor polish (`≤2` framing/label tweaks); fix or document before painting.
- **`RE-BLOCK`** — Structural defect (axis/grounding/Hold+Burst/tempo/flattening); **STOP** and run a `$0` Blender revision first!

---

## 4. Mode C — Animated-Scene vs. Previs Diff Review (Post-Generation)

When reviewing rendered AI video clips (or hand-drawn/final animation) against the locked Blender previs:

1. **Gather Evidence:** Extract labeled `2 fps` sheets (plus apex frames & audio waveform/peaks) for both the **animated cut** and matching **Blender previs shots**. Never review text descriptions alone.
2. **Score Each Shot `/10` on 6 Gates:**
   - **Camera / Lens Match** (did the AI flatten `18mm` worm's-eye / `85mm` tele back toward `50mm` eye-level?)
   - **Axis & Chirality** (screen travel match, L/R armor/badge/weapon-hand locks, glasses/silhouette canon?)
   - **Tempo & Cut-on-Action** (dead opening holds, `--extend` seam freezes, rushed or sluggish apexes?)
   - **Momentum, Gravity & Contact** (grounded boots, teleporting slides, floating knees, rigid weapon shafts?)
   - **FX & Impact Fidelity** (polygon/proxy mesh leaks, phantom sticks, boomerang dodge orbs, missing ribbon trails, flare bleed?)
   - **Readability & Scale** (consistent hero-to-titan ratio, unobstructed silhouettes, clean threat air gaps?)
3. **Classify Every Defect Into One of Two Buckets:**
   - **`POST-EDIT FIXABLE ($0)`:** Dead start/tail holds (`trim`), sluggish/even pacing (`speed-ramp EDL`), missing impact punch (`2f` stark flash + `3–5f` hit-stop + decay shake + `36 Hz` sub-drop), tiny edge artifacts (`1.06–1.14×` punch-zoom crop), missing silence drop (`120–160ms` digital-zero vacuum). Hand straight to **`sakuga-post-edl`**!
   - **`MUST RE-ROLL (Node-Isolated)`:** Flattened camera horizon, broken anatomy/extra limbs, wrong weapon chirality, severe scale collapse (`4.5× → 1.8×`), low-poly facet leak, teleporting unanchored feet, or missing key action beat. **Issue a surgical re-roll ticket ONLY for that failing shot — never regenerate clean neighbors!**

### Mode C Re-Roll Ticket Format
```text
SHOT: [ID] | VERDICT: [PASS / CONDITIONAL / RE-ROLL] | SCORES: Cam _/10 · Axis _/10 · Tempo _/10 · Phys _/10 · FX _/10 · Scale _/10
DRIFT: [exact timestamps t0–t1s + concrete defect observed]
BUCKET: [POST-EDIT ($0) | RE-ROLL (isolated)]
FIX: [exact prompt/keyframe/control tweak — e.g. drop raw 3D MP4, omit fixed-angle biome plate, lock empty off-hand 0.0–0.5s, re-paint END in settled state, switch to composite scale plate]
```

---

## 5. Compact *e-konte* Shot Card Template

```text
ID: [Sxx] | MOVE: [name] | STYLE: [#primary + #accent] | MODE: [HOLD / BURST] | FRAMES: [f0–f1 (dur)]
CAM: [world (x,y,z) -> tgt (x,y,z)] | LENS: [mm] | PITCH/ROLL: [° / °] | PATH: [locked / push / dolly / crane / orbit / whip]
AXIS/EYE: [L->R | R->L | REV] · dominant arm [FG/BG] · eye-trace [y=%] · hero fill [~% H]
FG / MG / BG: [repoussoir or wipe] | [<=2 actors + FX plane] | [grounded arch + key/moon pos]
ACTION: [Attack/Move -> Dodge/Block -> Recoil -> Recovery (single causal beat!)]
TRANS OUT: [McCloud + film cut + exact frame cue] | AUDIO: [J/L-cut, vacuum ms, Foley, sub-Hz]
CANON: [scale ratio, L/R chirality, prop state, 2-frame Start+End notes]
```

---

## 6. Fight Shot Variety, Sequencing & Hybrid Duel Craft

Distilled from high-craft cinematic anime/crossover duels — use this playbook whenever composing a **brand-new fight turn** so sequences feel directed rather than repeating wide 2-shots:

### A. Rotate the 7-Shot Fight Vocabulary
1. **Establishing Wide 2-Shot (`16–24mm`):** Locks arena geography, floor spacing, scale ruler, and key/moon landmark.
2. **Close-Up / Standoff (`50–85mm`):** Eyes, glasses/scar glint, breath plumes, dialogue shot/reverse-shot — sets intent & stakes before the first blow.
3. **Over-the-Shoulder (`20–28mm`):** Hero-side low OTS (awe/threat) or titan-side high OTS (forced dominance hierarchy).
4. **Surface / Weapon Micro-Insert (`0.5–1.2s`):** Ground-level weapon drag carving grass/water, boot heel loading, hilt grip tightening, cracked tile, hand priming a sign/spell.
5. **Lateral Melee / Kinetic Beat (`24–35mm`):** Clean side/3/4 profile holding both incoming strike and block/evade/counter inside one readable frame.
6. **Upward Wind-Up / Apex Shot (`+12°–22°` low):** Sells mass, overhead haul, and aerial height (never flattened top-down!).
7. **Wide Pull-Back / Skid Aftermath:** Re-establishes distance via physical tracks (dual dirt/water wakes, crater rubble, rising dust), cleanly seeding the next turn's `START`.

### B. 6-Phase Escalation Blueprint (Default New-Turn Arc)
1. **Calm Hook / Standoff (`Hold`):** `2–4s` close-ups or medium 2-shot (eye-line, breath, cue) → break tension on weapon draw/ready.
2. **Tactile Commit (`Insert → Wind-Up`):** `0.6–1.0s` ground/contact insert (dragging steel/wood, boot plant) into an upward haul/coil.
3. **Opening Exchange (`Burst`):** Fast lateral clash or evade-and-counter (1 causal attack + reaction per short AI clip, or `2–3` crisp clashes in grounded duels).
4. **Elevation Flip / Counter (`OTS / Tight`):** Cut on physical weight transfer, blade deflection, or `120–160ms` silence drop into a contrasting height/angle.
5. **Climax Strike / Release (`Burst` + Hit-Stop):** Unobstructed silhouette impact against high-contrast BG (never buried inside an opaque light pillar) + `2f` flash / `3–5f` hit-stop / damped shake.
6. **Wide Pull-Back / Reset (`Hold`):** Pull wide onto aftermath skid tracks / cracked floor / drifting particles — becomes the exact settled `START` state for the next turn.

### C. Adjacent-Cut Contrast & Seam-Hiding Rules
- **Change ≥ 2 axes per cut:** Vary **Shot Size** (`Wide ↔ Medium ↔ Insert/ECU`), **Elevation** (`Low ↔ Eye ↔ High`), **Subject** (`Attacker ↔ Defender ↔ Weapon/Surface`), or **Mode** (`Hold ↔ Burst`). Never stack 3 consecutive wide 2-shots!
- **Alternate lens energy:** e.g., `18mm` dread/space → `85mm` intent/ECU → `24mm` lateral strike → `0.8s` surface insert → `18mm` pull-back skid.
- **Keep 1 continuity bridge across big jumps:** Preserve shared `180°` screen axis, incoming/outgoing motion vector, or eye-trace (`y = 40–55%`) so aggressive shot-size jumps still flow smoothly.
- **Inserts hide seams & boost punch:** Place `0.5–1.2s` tight inserts between tricky wide poses to eliminate awkward limb/arm-overlap transitions while multiplying perceived cinematic weight.
- **Short-cut rhythm + atmospheric glue:** Stitch fights from **`1–3s` single-beat cuts** bound by persistent particles (swirling dust, floating petals/ash, sparks, grass/water wakes, volumetric rim haze), consistent color grade, and punchy Foley — over half the perceived fidelity comes from shot variety, debris interaction, and sound rather than ultra-high-res character meshes.
- **Match render finish across reference plates (2D vs. 3D CG check):** Avoid unintentionally pairing a flat-ink 2D anime character ref with a hyper-textured 3D CG game ref inside the same shot unless deliberate crossover contrast is the goal.

### D. Power-Flex, Color-Script & AI-Safe Impact Craft
- **Stillness vs. kinetic chaos:** Contrast massive, ground-shaking giant wind-ups with minimal, unhurried hero motion (a half-step, slight wrist tilt, flat gaze) — economy of movement sells dominance faster than extra flurry frames.
- **Engulfing cast-shadow overhang:** Let a giant's cast shadow or backlit silhouette swallow the smaller hero whole; standing unflinching inside that shadow communicates both scale dread and composure at zero extra animation cost.
- **Asymmetric pre-contact telegraphing:** Give giants *heavy physical* tells *before* contact (floor cracking underfoot, dust lifting during weapon haul) and arcane/poised heroes *eerie stillness* tells (ripples/mist halting, droplets suspending, sound dipping).
- **Macro eye-flare & pupil-reflection triggers:** Tight cuts to an unblinking eye convey cold control; a sharp horizontal glint or dilating eye (hero or floating familiar) acts as an unmistakable trigger right before a sudden beam/strike. Reflecting a looming weapon or shadow inside a pupil sells scale cheaply.
- **Per-shot color-script shifts (highest AI ROI):** Prompt deliberate palette shifts per phase instead of frantic camera moves — cold desaturated mist for looming menace → crisp incandescent rim-light on hero cast → **`2–4f` pure-black single-color slash/laser line** or B&W impact flash (paired with brief blackout/audio dropout → delayed stagger reveal).
- **Color-coded spatial zones + mid-fight breather + 3-cut launch ramp:** Tag distinct arena zones by color temperature so ultra-fast `0.3–0.8s` cuts never lose geography; drop **1 calm `1.0–1.5s` physical-flex breather** between rounds (flexing grip, adjusting glasses/brim, exhaling mist) before the next eruption; and sell explosive launches with a **3-cut buildup (`boot-splash CU → eye ECU → launch`)** rather than one long run-up.
- **Debris cutaways beat prolonged grappling:** Replace risky continuous body-to-body melee clashes with localized surface-reaction inserts (shattering stone, shockwaves whipping cloaks, dust/ember clouds covering the lens) — heavier impact, fewer limb-merging artifacts.
- **What NOT to prompt in short-cut AI fights:** Avoid wild `360°` orbital/fisheye warps (bend architecture & shrink giant scale), hand-drawn smear/limb-multiplication prompts (temporal mush & extra fingers), prolonged grappling in one take, **persistent falling water / rain deluges across rapid cuts** (heavy flicker/morphing — swap for embers, ash, dust, and surface ripples!), crowd-collapse/multi-panel reaction grids, neon rainbow aura bloat, and city-nuke cloud-splits (erase dark-fantasy tone and tactile giant weight).

### E. Proven Sequencing Formulas & AI-Safe Camera-Angle Toolkit
- **Formula 1 — `Exchange → Reset → Breather → Rupture → Blitz` Loop** *(prevents fast-cut fatigue over longer fights):*
  `fast micro-cut exchange (2–4s) → wide geography reset (1s, dust settling) → calm physical-flex breather MCU (1.0–1.5s, hand flex / gear adjust) → arena-rupture wide (floor/stone erupting!) → tight reaction CU → extreme wide lateral blitz past vertical pillars`.
- **Formula 2 — `Launch-to-Impact Climax Stack`:**
  `boot/surface CU (0.35–0.6s) → eye/flare ECU (0.35–0.6s) → low-angle launch (0.5–0.8s) → slow-mo tension apex (0.6–1.0s) → 1–2f B&W or pure-black slash flash → wide recoil/skid → calm aftermath settle (1.5–2.5s)`.
- **Formula 3 — `Scale-Ladder Power Reveal`:**
  `macro contact detail (weapon crushing stone / fist clench) → engulfing cast shadow swallowing small hero → slow extreme low-angle tilt-up climbing giant's frame → macro eye/flare snap → delayed aftermath reveal`.
- **Power-Up Escalation Timing Grammar (`24 fps`, `~5.0–7.5s` earned buildup — never cram coil + eruption into 1 cut!):**

  | Phase | Mode | Frames (`s`) | Visual / Camera Beat | Audio Cue |
  | --- | --- | ---: | --- | --- |
  | 1. **Standoff / Ground** | `HOLD` | `36–48f` (`1.5–2.0s`) | Wide 2-shot establishing distance & calm baseline | Low wind / ambient drone |
  | 2. **Contact Tremor** | `BURST` | `16–20f` (`0.65–0.85s`) | Ground-level `35mm` heel/fist cracking stone; pebbles lift `10–15cm` | `32–38 Hz` sub-thud + rock crack |
  | 3. **Compression Coil / Inhale** | `HOLD` | `30–42f` (`1.25–1.75s`) | Tight `85mm` ECU: clamped jaw inhaling, veins tightening, dust/droplets rising silently, pinpoint eye glint | Rising tight inhale drone → **cut to `120–160ms` pure digital-zero silence vacuum!** |
  | 4. **Release / Eruption** | `BURST` | `32–42f` (`1.35–1.75s`) | Low `+20°–28°` angle climbing giant: pressurized steam/shockwave blasts outward (no neon aura bloat!), lens embers whipping | Explosive roar + layered crack/steam hiss |
  | 5. **Shadow / Observer Reaction** | `HOLD` | `26–36f` (`1.1–1.5s`) | Engulfing cast shadow swallowing smaller hero's unflinching gaze (stillness beats chaos!) | Quiet muted exhale / high wind |
  | 6. **Weapon Ready / Bridge** | `BURST` | `20–26f` (`0.85–1.1s`) | Ground-level weapon drag/grip tighten aligned cleanly to travel axis (`L→R`), seeding next shot's haul | Metallic scrape crescendo + J-cut haul |

- **AI-Safe Camera Angles (prefer these):**
  - *Low-angle wide track (`18–24mm`)* — anchors foot slides & scale.
  - *Extreme wide lateral side-track past pillars/arches* — vertical landmarks act as a **visual speedometer** without warping depth.
  - *Ground-level surface/footwork CU (`35–50mm`, `z ≈ 0.2–0.3m`)* — hides seams & sells mass/friction.
  - *Stacked `85mm` ECU shot/reverse-shot (eye, hand, weapon draw)* — sharpest detail, zero multi-limb risk.
  - *Slow vertical tilt-up / wide pull-back* — sells towering height & post-hit skid distance.
- **Fragile Angles (simulate in post or skip):** Don't prompt handheld shaky-cam inside tight interiors (add shake in `$0` post-edit instead!), long POV tunnel launches, or continuous spinning aerial tracks — they bend architecture and drift scale ratios.

### F. Mage / Spellcaster Sequencing & Camera-View Playbook
Distilled from tactical artillery duels (*Magical Girl Lyrical Nanoha* S1) and minimalist elemental casting (*Secrets of the Silent Witch*):

- **Sequence 4A — `Tactical Artillery Spell Stack` (Earned CC → Charge → Glare → Release → Payoff):**

  | Step | Mode | Camera View / Lens | Duration | Visual / Combat Beat |
  | --- | --- | --- | ---: | --- |
  | 1. **Focus / Device ECU** | `HOLD` | `85–135mm` tight core | `0.5–0.9s` | Weapon core flares, rails split, or spell sigil ignites |
  | 2. **Eye Lock-On ECU** | `HOLD` | `85mm` macro eye | `0.4–0.7s` | Warm/spell flare floods pupil (lock-on cue) |
  | 3. **Coaxial Firing Setup** | `BURST` | **High-angle `3/4` wide (`24–35mm`)** | `0.8–1.2s` | Floor rune circle + **3–4 coaxial shrinking rings** lined down barrel vector toward target *(never flat side view!)* |
  | 4. **CC / Bind-Ring Lock** | `BURST` | Medium-wide (`24–35mm`) | `0.6–0.9s` | Compact luminous cuffs clamp mobile target's wrists/ankles *before* long-charge finisher |
  | 5. **Glare-First Target CU** | `HOLD` | `50–85mm` face/collar | `0.5–1.0s` | Incoming spell color washes one side of target's face *before* beam lands (builds cheap dread!) |
  | 6. **Release & Impact Crown** | `BURST` | `18–24mm` extreme wide / vertical pillar | `0.8–1.4s` | `1–2f` pure white flash / cross-flare → sculpted water/debris crown + scuff/wear payoff |
  | 7. **Witness / Knockback** | `HOLD` | Slight Dutch cutaway or extreme wide | `0.6–1.0s` | Distant observer bathed in reflected sky glow, or tiny falling/skidding silhouette |
  | 8. **Aftermath Settle** | `HOLD` | Soft MCU (`50–85mm`) | `1.4–2.2s` | Calm downward gaze, weapon lowered, lingering sparks/mist |

- **Sequence 4B — `Poised Elemental Witch Tableau` (Stillness → Shape Contrast → Distant Boom → One-Eye Close):**

  | Step | Mode | Camera View / Lens | Duration | Visual / Combat Beat |
  | --- | --- | --- | ---: | --- |
  | 1. **Minimal Gesture Cast** | `HOLD` | Low/side `3/4` medium (`35–50mm`) | `1.2–1.8s` | Planted calm stance, **one raised hand / two-finger conductor gesture** conjuring un-inked ribbon |
  | 2. **Opposing Silhouette** | `HOLD` | Backlit profile (`35–50mm`, slow-mo) | `1.0–1.5s` | Jagged/angular counter-element erupts & shatters into flying shards |
  | 3. **Symmetrical Tableau** | `HOLD` | Level `0°` wide (`18–24mm`) | `1.5–2.2s` | Fluid ribbon (one side) vs. jagged spire (other); **dual-color ground bounce light** splits arena |
  | 4. **Breath / Emotional Insert** | `HOLD` | Soft CU (`85mm`) in mist/shards | `0.8–1.2s` | Optional psychological beat right before detonation |
  | 5. **Pillar-Framed Detonation** | `BURST` | **Deep FG-silhouetted extreme wide (`18mm`)** | `1.2–1.8s` | Camera pulled back **between dark piers/trunks**; tiny mage vs. towering white-hot collision plume |
  | 6. **One-Eye Closing Portrait** | `HOLD` | Dead-center medium (`50mm`) | `1.6–2.4s` | Half-shadowed hood/brim showing **one lit eye**, two-finger gesture, symmetrical ribbon coiled behind shoulders |

- **Mage Camera-View Quick Map (Pick Angle by Spell Function):**
  - **Beam / Cannon Force** → High-angle `3/4` wide (`24–35mm`) revealing coaxial rings in perspective down the firing axis.
  - **Barrier / Shield Parry** → Level `0°` side medium-wide (`28–35mm`), oversized geometric ward separating beam & braced caster (off-hand ward / weapon hand cocked rearward).
  - **Area / Sky Charge** → Low-angle vertical beacon shot (`20–24mm` tilted up, focus raised straight overhead like a lightning rod + heel/hem stabilizers).
  - **Peak Detonation Scale** → Deep foreground-silhouetted extreme wide (`18mm` framed through dark stone arches/trees, optional foreground spectator silhouette).
  - **Quiet Dominance** → Dead-center half-shadowed portrait (`50mm`), single lit eye, un-inked luminous ribbon coiling behind shoulders.
- **Blocking & Spell-Casting Mechanics:**
  - **3 Blocking / Defense Patterns:**
    1. *Off-hand directional geometric ward:* Extend the **empty off-hand flat** to spawn an oversized circular rune barrier (`2–4×` caster height) bracing against the beam/shockwave while the **weapon hand stays cocked rearward** for an instant counter; sell strain with split-leg bracing, swept-back hair/cloak, and blinding beam glare spilling across collar/cheek.
    2. *Cost & attrition beat:* Never let a shield negate massive force effortlessly — follow hard blocks with a `0.8–1.2s` hold showing **scuffed skin, torn hem/cloth, or heavy breathing** so stakes stay physical.
    3. *Elemental wrap / evasion signifiers:* Wrap fluid ribbons defensively around the shoulders (or erect faceted angular crystal plates that shatter into flying shards on hit), and flash compact **boot/heel glow stabilizers** on rapid side-steps or flips.
  - **3 Casting Mechanics (pick by spell weight!):**
    1. *Minimalist / One-Hand Conductor Cast (fast/poised):* Planted stillness, single raised hand or **two-finger conducting gesture** steering flexible un-inked elemental ribbons (no magic circle required).
    2. *Two-Handed Artillery / Railgun Cast (heavy directional):* Weapon/focus visibly **reconfigures** (core flare / split muzzle) → **3–4 coaxial shrinking rune rings** line up down the firing axis → two-handed braced rifle grip.
    3. *Vertical Beacon / Residual Harvest Cast (finisher):* Raise focus **straight overhead** like a lightning rod while a distant tilted halo **pulls scattered residual mana** from earlier clashes into a new core orb — visually earns why the climax dwarfs earlier hits!
  - **Trigger & Readability Cues:** Combine **core inscription / device shift** + **eye flare reflection** + **glare-first face wash on the target** before release.
- **Anti-Patterns for Mage Fights:** Never drop flat glowing additive beams with zero ground/face/cloth bounce light; never confuse spell roles with identical VFX shapes; never stand motionless charging a long finisher against a melee brute without a **bind-ring / barrier / distraction** window first; and never put coaxial ring cannons in flat `90°` profile (hides ring depth).

### G. Sword-Fight, Blade-Lock & Multi-Biome Duel Playbook
Distilled from stylized crossover duels (*Sekiro × Bloodborne* courtyard-to-temple staging) and kinetic seinen-ink blade exchanges (*SHINOBI* forest duel):

- **Sequence 5A — `Exterior → Interior Crossover Duel` (Spacing → Blade-Lock Twist → Biome Wipe → Coda):**

  | Step | Mode | Camera View / Transition | Visual / Combat Beat |
  | --- | --- | --- | --- |
  | 1. **Airborne Hook** | `BURST` | Steep worm's-eye vertical/wide | Taller attacker enters overhead (flaring coat framing sky) vs. low braced defender |
  | 2. **Clash + Top-Down Reset** | `HOLD` | Spark burst → **`90°` top-down pale ground** (`0.6–1.2s`) | Instant spacing map across leaves/petals reading exact blade-tip reach |
  | 3. **Flat Profile Blade-Lock** | `HOLD` | Level `0°` medium profile (bright steel vs. dark lattice) | Perpendicular parry locking katana vs. heavy curved/serrated weapon |
  | 4. **Concealed Off-Hand Switch** | `BURST` | **Tight OTS behind attacker** (same `180°` axis!) | Free hand draws surprise point-blank pistol/tool past defender's temple out of the lock |
  | 5. **Architectural Occlusion Wipe** | `BURST` | Full-height vertical pillar wipe + floating wood flecks | Seamless cut from bright daylight exterior → shadowed backlit interior |
  | 6. **Interior Rush → Micro-Plant** | `BURST` / `HOLD` | Low Dutch interior track → `0.5–0.8s` foot-plant CU | Slat-lit shoji backlight + lingering smoke puff hovering above crouched landing |
  | 7. **Diagonal Blade Reveal** | `HOLD` | **`45°` foreground blade divider** + rack focus | Crimson/lit blade splits frame foreground while next threat prays/waits in bokeh behind |
  | 8. **Micro-Prop Coda** | `HOLD` | Ground-level macro (`2.5–4.0s`) | Single rolling bead / dropped charm / quivering hilt across sunlit dust motes |

- **Sequence 5B — `Kinetic Ronin / Forest Duel` (Macro Hook → Escalating Exchanges → Graphite Cleave):**

  | Step | Mode | Camera View / Lens | Visual / Combat Beat |
  | --- | --- | --- | --- |
  | 1. **Eye Hook + Kinetic Blur** | `HOLD` → `BURST` | `85–135mm` eyes + terse line → tight jaw-line blur | Sets lethality & distance before cutting straight into steel contact |
  | 2. **Face-Level Overhead Parry** | `BURST` | Tight face-level ECU (`50–85mm`) | Vertical guard deflecting horizontal blade w/ incandescent sparks inches from nose |
  | 3. **Elevation Vault Drop** | `BURST` | Dutch dive → elevated mossy root/ledge drop | Heavy secondary weapon slam (axe/hammer/cleaver) shifting tempo downward |
  | 4. **First-Blood Micro-Pause** | `HOLD` | Calm CU (`0.8–1.4s`, eyes closed) | Fresh cheek cut + exhale against grey mist (*consequence pause*, NOT a dead reset!) |
  | 5. **Open-Palm Shove + Standoff** | `BURST` → `HOLD` | Macro palm-on-chest → wide OTS tree-trunk reset | Radial fabric tension folds blast opponent back to readable dual-wield stance |
  | 6. **Airborne Clash → Projectile** | `BURST` | Side wide leap w/ embers → **diagonal tracking spin** | Tucked-knee slash cuts straight into spinning `shuriken`/kunai through bokeh |
  | 7. **Low OTS Overhead X-Lock** | `BURST` | Low hero OTS (`24–28mm`) | Dual-blade cross-parry silhouette showering embers in clear mid-frame air |
  | 8. **Monochrome *Genga* Cleave** | `BURST` | **`2–3f` raw off-white graphite sketch impact frame** | Thick cedar trunk/pillar cleanly **severed horizontally**, upper half drifting off w/ splinters |
  | 9. **Profile Clinch Hold** | `HOLD` | Tight side profile (`1.5–3.0s`) | Exhausted blade/forearm press holding tension to hard cut |

- **Sequence 5C — `Elemental Martial-Arts × Blade Multi-Biome Duel` (Single-Palette Glue → Torque → Hue Impact → Disarm Proof → Coda):**

  | Step | Mode | Camera View / Lens | Visual / Combat Beat |
  | --- | --- | --- | --- |
  | 1. **Low Charge & Canopy Vortex** | `BURST` | Ground-skim → **`90°` straight-up worm's-eye** | Turns wild spinning attacks into a concentric wind vortex ringed by vertical foliage/leaves |
  | 2. **Foot-Plant Torque → Hue Impact** | `BURST` | `0.15m` skid macro → point-blank CU | Weight-transfer insert (`setup → torque`) smashing into **saturated attacker-hue impact flood** + white-rimmed target & flaring eyes |
  | 3. **Split-Plane FG Weapon Drag** | `BURST` | Low wide w/ giant FG blade diagonal | Sparking tip fills near plane while unarmed defender skids small in midground against geometric grid (`shoji`/pillars) |
  | 4. **Radial-Blur Sprint Transition** | `BURST` | Behind-back corridor chase | Dual glowing trailing streaks + directional ground blur pulling straight toward next arena landmark (`gate`/`arch`) |
  | 5. **Embedded-Weapon Disarm Proof** | `HOLD` | High-angle aftermath | Opponent's blade **physically wedged into stone wall/ground** — instant wordless loss cue |
  | 6. **Hairline-Miss Dual-Hue Profile** | `HOLD` | Extreme tight side profile | Warm attacker glow veins across brow while cool enemy beam/blade slices inches overhead (dual-hue horizontal split) |
  | 7. **God's-Eye Crater Scale Reveal** | `HOLD` | `90°` overhead wide | Massive radial impact crater framed by vibrant foliage/roofs, lone tiny figure dead-center |
  | 8. **Unclenched-Hand Tactile Coda** | `HOLD` | Macro CU (`≥4.0s`) | Victor's relaxed open hand in warm rim-light — echoes and releases the clenched violence of Step 2 |

- **Sword-Fight & Multi-Biome Camera / Continuity Checklist:**
  - **Single-palette multi-biome glue:** Across `3–5` sets (even indoors through slatted doors), hold **one master atmosphere grade** (e.g., golden-hour haze + backlit dust) plus **two locked complementary VFX signatures** (warm vs. cool) — and bridge every arena hop with a `2–3f` occlusion/dust wipe.
  - **Steel needs dark backing:** Frame vertical blade-locks against dark timber/lattice/shadowed foliage so edges razor-read without neon glows.
  - **Reserve `90°` top-down** strictly for crisp `0.6–1.2s` **grounded spacing resets** on pale stone/leaves (or final **crater consequence reveals**) — never for aerial flips.
  - **Earn close-quarters surprises inside the same axis:** Shoot `blade-lock → off-hand pistol/dagger` as an OTS reveal without flipping left/right screen sides.
  - **Guard AI duel failure modes:** Lock **prosthetic/sidearm arm ownership (`L` vs `R`)**, **asymmetric trouser/leg panels**, and **armor bulk** explicitly on every wide kick, reset, and profile clinch (prevents swapped arms, leg color drift, bulkier CU armor, & fused forearm-to-chin tangles), and insert a wide reset or surface cut between bare-palm shoves and drawn-blade grips.
