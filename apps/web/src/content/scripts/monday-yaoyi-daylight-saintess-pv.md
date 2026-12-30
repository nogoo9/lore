---
title: "曜一 · 白晝聖女 PV (v8.0) — Prompts, Inputs & Artifacts"
subtitle: "Complete per-move reference sheet separating actual Omni Gen-1 inputs from upstream canon references and design-only 3D studies (53.08s, 1080p)"
filmSlug: "monday-yaoyi-daylight-saintess-pv"
duration: "0:53"
youtubeUrl: "https://youtu.be/bWAPFguy5bI"
date: "Dec 31, 2026"
summary: "Archival production record for 曜一 · 白晝聖女 — 角色介紹 PV (v8.0): exact separation of actual Gen-1 2K start plates fed to Omni 1.2 Flash vs. upstream canon refs and human-only 3D Fight-1 studies, verbatim plate and video prompts, interaction IDs, QA sheets, and looping move GIFs."
---

Archival production record for **曜一 · 白晝聖女 — 角色介紹 PV** (`v8.0` final cut, published on YouTube at [youtu.be/bWAPFguy5bI](https://youtu.be/bWAPFguy5bI), in [Short Films](/films/?film=monday-yaoyi-daylight-saintess-pv), and covered in [Rebuilding Monday's Character Intro PV](/blog/rebuilding-monday-character-intro-v2/)).

Every combat clip (`C1–C6`) is an independent **Gen-1 `1080p`** `--first-frame` render via `gemini-omni-1.2-flash`: **zero** `--previous-interaction-id`, **zero** daisy-chaining from the previous clip's last frame, and strictly **one** `-i` image file (its own clean `2K` start plate) passed to the video model.

## 1. Locked Release Specs & Pipeline Flow

<figure class="story-plate story-plate--wide" data-lightbox-src="/media/blog/monday-pv-v2/resources/v8-pipeline-flow.svg" data-lightbox-title="PV6 v8.0 Gen-1 Multi-Shot Pipeline" data-lightbox-desc="Upstream canon refs paint the six clean 2K start plates (P1–P6); those single plates are the only image inputs passed to Omni 1.2 Flash alongside timed video prompts.">
  <img src="/media/blog/monday-pv-v2/resources/v8-pipeline-flow.svg" alt="Diagram showing Canon Refs feeding 2K Plate Gen to produce actual inputs P1–P6, which enter Omni 1.2 Flash as a single -i image per clip alongside timed video prompts inspired by the 3D Fight-1 library, outputting the 1080p 24fps v8.0 master" loading="eager" decoding="async" />
  <figcaption>Exact separation of actual Omni <code>-i</code> inputs (gold) vs. plate-gen refs (blue) and design-only 3D Fight-1 choreography inspiration (dashed rose).</figcaption>
</figure>

<table class="blog-table">
<thead>
<tr><th>Item</th><th>Final Value</th></tr>
</thead>
<tbody>
<tr><td><strong>Title</strong></td><td>曜一 · 白晝聖女 — 角色介紹 PV | Monday: The Daylight Witch (v8.0)</td></tr>
<tr><td><strong>Runtime</strong></td><td><code>53.08s</code> (<code>1,274</code> frames @ <code>24 fps</code> CFR, incl. exact <code>5.00s</code> <code>#060912</code> YouTube End-Screen tail)</td></tr>
<tr><td><strong>Combat Block</strong></td><td><code>424f</code> @ strict <code>1.00×</code> native speed + <code>23f</code> crisp static hold pauses = <code>447f</code> (<code>18.63s</code>)</td></tr>
<tr><td><strong>Format</strong></td><td><code>1920×1080</code> (<code>16:9</code>), H.264, <code>yuv420p</code>, <code>bt709</code> (<code>tv</code> range), zero decode errors</td></tr>
<tr><td><strong>Audio Tracks</strong></td><td>Dual-track Multi-language Audio: Mandarin primary (<code>zho</code>) + standalone English <code>.m4a</code> (<code>eng</code>)</td></tr>
<tr><td><strong>Captions</strong></td><td><code>13</code>-cue Traditional Chinese <code>.srt</code> + <code>13</code>-cue English <code>.srt</code></td></tr>
<tr><td><strong>Plate Models</strong></td><td>Built-in Nano Banana 3 (<code>P1</code>, <code>$0</code>) · <code>gemini-3.1-flash-image</code> CLI (<code>P2–P6</code>, <code>2K</code>)</td></tr>
<tr><td><strong>Video Model</strong></td><td><code>gemini-omni-1.2-flash</code> (<code>360p</code> risk proofs for <code>C1/C2</code>, then 6× Gen-1 <code>1080p</code>)</td></tr>
<tr><td><strong>QA Metrics</strong></td><td><code>MAX MAD=39.53 @ f376</code> · Red-border flashes: <code>0</code> · Tail color match: <code>(5,9,17)→(5,9,16)</code></td></tr>
</tbody>
</table>

## 2. Shared References, Inputs & Master Audits

### A. References Used to Generate the Actual Inputs *(NOT fed to Omni)*

These canon sheets were passed **only** to the `2K` plate painter (`P1–P6`). Exact `Image 1 / 2 / 3` ordering per plate is listed inside each clip section below (`P5` used only `LOCK` + `S01b`).

<div class="blog-stage-grid">
  <figure data-lightbox-src="/media/blog/monday-pv-v2/resources/ref-lock-nobelt.webp" data-lightbox-title="Canon Ref · LOCK (MONDAY_V7_4_CLEAN_LOCK_NOBELT)" data-lightbox-desc="Identity lock fed to P1–P6 plate painting only — never passed directly to Omni.">
    <img src="/media/blog/monday-pv-v2/resources/ref-lock-nobelt.webp" alt="Monday unbelted charcoal plaid identity lock sheet used for plate painting only" loading="lazy" decoding="async" />
    <figcaption><code>LOCK</code> · Identity &amp; costume lock</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/resources/ref-s01b-face.webp" data-lightbox-title="Canon Ref · S01b (S01b_v7_4)" data-lightbox-desc="Face, glasses, and cel-ink style lock fed to P1–P6 plate painting only.">
    <img src="/media/blog/monday-pv-v2/resources/ref-s01b-face.webp" alt="Close-up face and glasses glint style lock frame S01b" loading="lazy" decoding="async" />
    <figcaption><code>S01b</code> · Face &amp; ink style lock</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/resources/ref-s01c-scale.webp" data-lightbox-title="Canon Ref · S01c (S01c_v7_4_NOBELT)" data-lightbox-desc="Courtyard flagstones, crimson blood moon, and giant Horlicks scale lock fed to P1–P4 and P6 only.">
    <img src="/media/blog/monday-pv-v2/resources/ref-s01c-scale.webp" alt="Wide courtyard scale lock showing Monday, blood moon, and giant Horlicks" loading="lazy" decoding="async" />
    <figcaption><code>S01c</code> · Courtyard, moon &amp; Horlicks scale</figcaption>
  </figure>
</div>

The **original Fight-1 3D Blender library** below was **human / prompt design reference only** — none of these clips or GIFs were passed to the image generator or to Omni `1.2 Flash`.

<div class="blog-stage-grid">
  <figure data-lightbox-src="/media/blog/monday-pv-v2/resources/fight1-3d-overview-3x3.webp" data-lightbox-title="3D Fight-1 Library Overview (3×3)" data-lightbox-desc="All nine reverse-engineered Blender moves (amber = right limbs, cyan = left limbs, magenta = magic arc). Design reference only.">
    <img src="/media/blog/monday-pv-v2/resources/fight1-3d-overview-3x3.webp" alt="3x3 overview of the nine original 3D Blender Fight-1 reference moves" loading="lazy" decoding="async" />
    <figcaption>Fight-1 3D overview (design ref only)</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/blender-moves/02-flash-step-evade.gif" data-lightbox-title="Unused 3D Ref · 02 Flash-Step Evade" data-lightbox-desc="Skipped in v8.0 to keep the showcase focused on offensive moves.">
    <img src="/media/blog/monday-pv-v2/blender-moves/02-flash-step-evade.gif" alt="3D mannequin performing Flash-Step Evade (skipped in v8.0)" loading="lazy" decoding="async" />
    <figcaption><code>02</code> Flash-Step Evade <em>(skipped)</em></figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/blender-moves/09-daylight-guard.gif" data-lightbox-title="Unused 3D Ref · 09 Daylight Guard" data-lightbox-desc="Closing guard lunge stance — not rendered as a separate v8.0 clip.">
    <img src="/media/blog/monday-pv-v2/blender-moves/09-daylight-guard.gif" alt="3D mannequin holding Daylight Guard stance (unused in v8.0)" loading="lazy" decoding="async" />
    <figcaption><code>09</code> Daylight Guard <em>(unused stance)</em></figcaption>
  </figure>
</div>

### B. Actual Inputs Used — Overview *(ONLY images fed to Omni)*

<figure class="story-plate story-plate--wide" data-lightbox-src="/media/blog/monday-pv-v2/resources/all-6-plates-3x2.webp" data-lightbox-title="All 6 Gen-1 2K Start Plates (P1–P6)" data-lightbox-desc="The only image inputs handed to gemini-omni-1.2-flash — one clean 2K plate per clip, zero chaining.">
  <img src="/media/blog/monday-pv-v2/resources/all-6-plates-3x2.webp" alt="3x2 contact sheet showing all six Gen-1 2K start plates P1 through P6" loading="lazy" decoding="async" />
  <figcaption>All six Gen-1 <code>2K</code> start plates (<code>P1–P6</code>) — the only images passed via <code>-i</code> to Omni <code>1.2 Flash</code>.</figcaption>
</figure>

### C. Master Outputs &amp; Audits

<figure class="story-plate story-plate--wide" data-lightbox-src="/media/blog/monday-pv-v2/resources/pause-and-pivot-1to1.webp" data-lightbox-title="1:1 Pause &amp; Pivot Frame Audit" data-lightbox-desc="Every static hold pause frame inspected at 1:1 to guarantee zero smears, double wands, or melted faces.">
  <img src="/media/blog/monday-pv-v2/resources/pause-and-pivot-1to1.webp" alt="1:1 pixel verification grid covering all pause holds and the 180-degree half-pivot" loading="lazy" decoding="async" />
  <figcaption>1:1 inspection sheet verifying every static hold pause and the safer 180° half-pivot.</figcaption>
</figure>

<div class="blog-stage-grid">
  <figure data-lightbox-src="/media/blog/monday-pv-v2/v8-proof-4x3.webp" data-lightbox-title="Final 12-Beat 1080p Proof (4×3)" data-lightbox-desc="Twelve story beats from S01c reveal through Dayrise climax and Kopi return.">
    <img src="/media/blog/monday-pv-v2/v8-proof-4x3.webp" alt="4x3 proof sheet of all twelve beats in the v8.0 1080p master" loading="lazy" decoding="async" />
    <figcaption>12-beat final <code>1080p</code> proof (<code>4×3</code>)</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/v8-consistency-3x3.webp" data-lightbox-title="Character Consistency Audit (3×3)" data-lightbox-desc="Nine crops spanning 5.9s to 24.6s across all six independent Gen-1 clips.">
    <img src="/media/blog/monday-pv-v2/v8-consistency-3x3.webp" alt="3x3 close-up consistency audit of Monday across v8.0" loading="lazy" decoding="async" />
    <figcaption>Consistency audit (<code>3×3</code>)</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/resources/finale-and-5s-tail-4x2.webp" data-lightbox-title="Finale &amp; 5.00s End-Screen Tail (4×2)" data-lightbox-desc="Verifying smooth fade-out and exact BT.709 color match across the final 5-second YouTube End-Screen tail.">
    <img src="/media/blog/monday-pv-v2/resources/finale-and-5s-tail-4x2.webp" alt="4x2 contact sheet showing the closing epilogue and 5-second dark End-Screen tail" loading="lazy" decoding="async" />
    <figcaption>Finale &amp; <code>5.00s</code> dark tail (<code>4×2</code>)</figcaption>
  </figure>
</div>

## 3. Shared Verbatim Prompt Blocks

- **`CHAR_LOCK`** *(injected verbatim into every `C1–C6` Omni video prompt — actual text input)*:
  > Keep Monday's exact appearance from the starting frame throughout: slender mid-20s mage, SHORT chin-length black bob hair, sharp cel-shaded gothic anime face with bold clean ink outlines, round wire-rimmed glasses, matte black felt pointed witch hat with round distressed brass 'M' disc and one tiny cross charm hanging from the bent hat tip (clean smooth brim underside), tattered dark cloak, oversized loose unbelted dark charcoal plaid flannel button-down shirt-dress (NO waist belt, NO extra hip pouch — ONLY the single plain diagonal brown leather crossbody strap going from viewer-right shoulder to viewer-left hip!), matte black-charcoal horizontal striped thigh-highs, black lace-up combat boots. PROP LOCK: RIGHT hand holds STRICTLY ONE gnarled dark wooden twig wand throughout (zero second wand, zero scythe, zero staff!). LEFT hand is completely EMPTY open palm with relaxed spread fingers throughout (0.0-0.5s and entire shot).
- **`STYLE_TAIL`** *(injected verbatim into every `C1–C6` Omni video prompt — actual text input)*:
  > Single unbroken continuous shot, zero scene cuts, zero camera teleporting. Strictly full-color silky pure 2D hand-inked gothic cel-shaded anime frames with smooth dark slate mist gradients, soft natural cel ink weight (zero over-sharpened halos, zero ringing, zero 3D polygon facets), zero monochrome flashes, zero crimson-bordered impact frames, zero small floating cats, zero rain, zero text, zero subtitles, zero watermarks, zero borders. SFX only, zero music, zero dialogue.
- **`CANON_CHAR`** *(injected verbatim into `P2–P6` `gemini-3.1-flash-image` plate prompts)*:
  > exact same young woman mage (Monday, slender mid-20s, ~7.3 heads proportion, short chin-length black bob hair, sharp cel-shaded anime face, bold clean black ink outlines, round wire-rimmed glasses, plain clean matte black felt pointed witch hat with round distressed brass 'M' disc emblem and one tiny brass cross charm hanging from the bent hat tip, tattered dark charcoal cloak with round dark clasp, oversized LOOSE dark charcoal plaid flannel button-down shirt-dress with open V-neck, rolled sleeves, front button row, flat unpleated split hem, completely unbelted smooth waist with ONLY one plain diagonal brown leather crossbody satchel strap and small brown hip pouch, matte black-and-charcoal horizontal striped thigh-high socks, black lace-up combat boots)

## 4. Clip `C1` — `M1 月牙` (Crescent Arc) + `M2 暮旋` (Twilight Roundhouse)

- **Actual input used (single `-i` fed to Omni):** `P1_C1_M1M2_2K.jpg` (`$0` built-in NB3, `1.40 MB`)
- **References used to generate `P1` (NOT fed to Omni):**
  - *Plate-generator refs:* `Image 1 = LOCK` · `Image 2 = S01b` · `Image 3 = S01c`
  - *Choreography ref only (not passed to any model):* `01-crescent-arc` + `03-twilight-roundhouse`
- **Outputs &amp; QA:**
  - `360p` risk proof ID: `v1_ChYwREkxYS1QaEU0S0Q2OTRQbGRtRFdBEhYwREkxYS1QaEU0S0Q2OTRQbGRtRFdB`
  - `1080p` Gen-1 clip (`4s / 96f`, `7.82 MB`) ID: `v1_ChdEek0xYTlla0lmNjl6N3NQLXV2MmlBYxIXRHpNMWE5ZWtJZjY5ejdzUC11djJpQWM`
  - Used in `v8.0`: `f004..f088` (`85f` @ `1.00×`) + **`3f` hold @ `f066`** (`pulse=0.08`, `shake=2.5px`) = `88f` (`3.67s`)

<div class="blog-stage-grid">
  <figure data-lightbox-src="/media/blog/monday-pv-v2/plates/p1-c1-m1m2.webp" data-lightbox-title="ACTUAL INPUT · P1 → C1" data-lightbox-desc="The only image file fed via -i to Omni 1.2 Flash for Clip C1.">
    <img src="/media/blog/monday-pv-v2/plates/p1-c1-m1m2.webp" alt="P1 start plate for C1" loading="lazy" decoding="async" />
    <figcaption><strong>Input:</strong> <code>P1</code> start plate</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/blender-moves/01-crescent-arc.gif" data-lightbox-title="DESIGN REF · 01 Crescent Arc (3D)" data-lightbox-desc="Human choreography reference only — not passed to image or video models.">
    <img src="/media/blog/monday-pv-v2/blender-moves/01-crescent-arc.gif" alt="Original 3D Crescent Arc reference" loading="lazy" decoding="async" />
    <figcaption><strong>3D ref:</strong> <code>01</code> Crescent Arc</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/blender-moves/03-twilight-roundhouse.gif" data-lightbox-title="DESIGN REF · 03 Twilight Roundhouse (3D)" data-lightbox-desc="Human choreography reference only — not passed to image or video models.">
    <img src="/media/blog/monday-pv-v2/blender-moves/03-twilight-roundhouse.gif" alt="Original 3D Twilight Roundhouse reference" loading="lazy" decoding="async" />
    <figcaption><strong>3D ref:</strong> <code>03</code> Twilight Roundhouse</figcaption>
  </figure>
</div>

<div class="blog-stage-grid">
  <figure data-lightbox-src="/media/blog/monday-pv-v2/resources/qa-c1-360p.webp" data-lightbox-title="OUTPUT QA · C1 360p Risk Proof (6×4)" data-lightbox-desc="Pre-1080p proof confirming the safer 180-degree half-pivot.">
    <img src="/media/blog/monday-pv-v2/resources/qa-c1-360p.webp" alt="C1 360p risk proof 6x4 contact sheet" loading="lazy" decoding="async" />
    <figcaption><strong>QA:</strong> <code>C1</code> <code>360p</code> proof</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/resources/qa-c1-1080p.webp" data-lightbox-title="OUTPUT QA · C1 1080p Gen-1 (6×4)" data-lightbox-desc="Final Gen-1 1080p contact sheet across all 96 frames.">
    <img src="/media/blog/monday-pv-v2/resources/qa-c1-1080p.webp" alt="C1 1080p Gen-1 6x4 contact sheet" loading="lazy" decoding="async" />
    <figcaption><strong>QA:</strong> <code>C1</code> <code>1080p</code> Gen-1</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/moves/02-muxuan-roundhouse.gif" data-lightbox-title="OUTPUT · M2 暮旋 Twilight Roundhouse" data-lightbox-desc="Final v8.0 clip loop (f44..f84).">
    <img src="/media/blog/monday-pv-v2/moves/02-muxuan-roundhouse.gif" alt="Final v8.0 Twilight Roundhouse move GIF" loading="lazy" decoding="async" />
    <figcaption><strong>Output:</strong> M2 暮旋 (<code>f44..f84</code>)</figcaption>
  </figure>
</div>

<figure class="story-plate" data-lightbox-src="/media/blog/monday-pv-v2/moves/01-yueya-crescent.gif" data-lightbox-title="OUTPUT · M1 月牙 Crescent Arc" data-lightbox-desc="Final v8.0 clip loop (f10..f37).">
  <img src="/media/blog/monday-pv-v2/moves/01-yueya-crescent.gif" alt="Final v8.0 Crescent Arc move GIF" loading="lazy" decoding="async" />
  <figcaption><strong>Output:</strong> M1 月牙 · Crescent Arc (<code>f10..f37</code>)</figcaption>
</figure>

- **Plate prompt (`P1`, built-in NB3 `image-generator` brief; refs `[LOCK, S01b, S01c]`):**
  > 16:9 dark nocturnal Castlevania cel-shaded anime knee-up 3/4 medium hero combat frame (50mm, shallow DOF) using `MONDAY_V7_4_CLEAN_LOCK_NOBELT.jpg`, `S01b_v7_4.jpg`, and `S01c_v7_4_NOBELT.jpg`. Solo Monday (~7.3 heads, x=42%, facing right, sharp cel-shaded face ~18–20% height, short chin-length black bob, round brass `M` hat + tiny cross charm, unbelted loose dark charcoal plaid flannel shirt-dress, plain diagonal brown crossbody strap + small hip pouch, striped thigh-highs, tattered cloak). Coiled lunge ready to slash L→R; RIGHT hand holding strictly ONE gnarled twig wand with violet-silver spark; LEFT hand completely EMPTY open palm. Soft blurred stone aqueduct arches + pale mist behind hat; no cats, no giant plush monster, no text, no rain. *(Note: actual saved `v2` centered her at ~x=52%, head ~12–13% height, clouds sharp behind hat — visually approved.)*
- **Video prompt (`C1_M1M2`, `gemini-omni-1.2-flash`, `-i P1_C1_M1M2_2K.jpg`, `4s`, `1080p`):**
  > Use this image as the starting frame. 50mm knee-up / mid-thigh 3/4 medium hero combat shot in a misty gothic stone aqueduct courtyard. `[CHAR_LOCK]` Shallow depth of field keeps distant wet stone arches softly blurred with pale mist behind her dark hat and short bob for razor silhouette clarity. Subtle dynamic tracking dolly-right with slight roll (0 to +6 degrees back to 0) hugging her momentum — keep the camera close (mid-thigh / knee-up medium framing throughout, do NOT pull back wide!) so her face stays large and crisp on screen the entire shot! [0.0-0.55s] Immediate active spring coil straight out of her starting lunge (zero idle pause or fade-in); rear shoulder loads and the pale silver-violet spark sharpens on her single twig wand tip. [0.55-1.35s] MOVE 1 — CRESCENT ARC: Crisp diagonal-horizontal wand slash sweeping left-to-right across the foreground, carving a razor-thin luminous pale-silver and rose-violet crescent ribbon; brief 0.2s fluid follow-through deceleration. [1.35-1.95s] Plant right foot solidly and execute a SAFER 180-DEGREE HALF-PIVOT hip whip (DO NOT turn her back fully to the camera! Keep her face clearly visible in 3/4 front-right view throughout the pivot!) while her dark cloak flares cleanly beneath shoulder level. [1.95-2.95s] MOVE 2 — TWILIGHT ROUNDHOUSE: Explosive high right-leg crescent roundhouse kick whipping left-to-right carving a wide luminous horizontal rose-magenta and ivory arc ring across the misty foreground; her crisp cel-shaded 3/4 face, glasses, and pointed witch hat stay locked razor-sharp facing the camera! [2.95-4.0s] Smooth athletic recoil chamber pulling the kicking right leg neatly through, leaning momentum upward-right in clean follow-through (no awkward freeze). `[STYLE_TAIL]` Sound design: wet flagstone pivot crunch, sharp cloak whip, singing crescent arcane swoosh.

## 5. Clip `C2` — `M3 逆月` (Inverted Moon)

- **Actual input used (single `-i` fed to Omni):** `P2_C2_M3_2K.jpg` (`gemini-3.1-flash-image`, `2.86 MB`)
- **References used to generate `P2` (NOT fed to Omni):**
  - *Plate-generator refs:* `Image 1 = LOCK` · `Image 2 = S01c` · `Image 3 = S01b`
  - *Choreography ref only (not passed to any model):* `04-inverted-moonflip`
- **Outputs &amp; QA:**
  - `360p` risk proof ID: `v1_ChcwREkxYTZmQ05JcThtTk1QOXN5dWdRVRIXMERJMWE2ZkNOSXE4bU5NUDlzeXVnUVU`
  - `1080p` Gen-1 clip (`3s / 72f`, `8.79 MB`) ID: `v1_ChdFRE0xYThfU0Zybko0dDRQbGFLRzBBVRIXRURNMWE4X1NGcm5KNHQ0UGxhS0cwQVU`
  - Used in `v8.0`: `f006..f066` (`61f` @ `1.00×`) + **`3f` hold @ `f026`** (`pulse=0.09`, `shake=2.5px`) = `64f` (`2.67s`)

<div class="blog-stage-grid">
  <figure data-lightbox-src="/media/blog/monday-pv-v2/plates/p2-c2-m3.webp" data-lightbox-title="ACTUAL INPUT · P2 → C2" data-lightbox-desc="The only image file fed via -i to Omni 1.2 Flash for Clip C2.">
    <img src="/media/blog/monday-pv-v2/plates/p2-c2-m3.webp" alt="P2 start plate for C2" loading="lazy" decoding="async" />
    <figcaption><strong>Input:</strong> <code>P2</code> start plate</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/blender-moves/04-inverted-moonflip.gif" data-lightbox-title="DESIGN REF · 04 Inverted Moonflip (3D)" data-lightbox-desc="Human choreography reference only — not passed to image or video models.">
    <img src="/media/blog/monday-pv-v2/blender-moves/04-inverted-moonflip.gif" alt="Original 3D Inverted Moonflip reference" loading="lazy" decoding="async" />
    <figcaption><strong>3D ref:</strong> <code>04</code> Inverted Moonflip</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/moves/03-niyue-inverted.gif" data-lightbox-title="OUTPUT · M3 逆月 Inverted Moon" data-lightbox-desc="Final v8.0 clip loop (f08..f58).">
    <img src="/media/blog/monday-pv-v2/moves/03-niyue-inverted.gif" alt="Final v8.0 Inverted Moon move GIF" loading="lazy" decoding="async" />
    <figcaption><strong>Output:</strong> M3 逆月 (<code>f08..f58</code>)</figcaption>
  </figure>
</div>

<div class="blog-stage-grid">
  <figure data-lightbox-src="/media/blog/monday-pv-v2/resources/qa-c2-360p.webp" data-lightbox-title="OUTPUT QA · C2 360p Risk Proof (4×3)" data-lightbox-desc="Pre-1080p proof verifying headroom across the crimson blood moon.">
    <img src="/media/blog/monday-pv-v2/resources/qa-c2-360p.webp" alt="C2 360p risk proof 4x3 contact sheet" loading="lazy" decoding="async" />
    <figcaption><strong>QA:</strong> <code>C2</code> <code>360p</code> proof</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/resources/qa-c2-1080p.webp" data-lightbox-title="OUTPUT QA · C2 1080p Gen-1 (4×3)" data-lightbox-desc="Final Gen-1 1080p contact sheet across all 72 frames.">
    <img src="/media/blog/monday-pv-v2/resources/qa-c2-1080p.webp" alt="C2 1080p Gen-1 4x3 contact sheet" loading="lazy" decoding="async" />
    <figcaption><strong>QA:</strong> <code>C2</code> <code>1080p</code> Gen-1</figcaption>
  </figure>
</div>

- **Plate prompt (`P2`, `gemini-3.1-flash-image`; refs `[LOCK, S01c, S01b]`):**
  > 16:9 dark nocturnal gothic Castlevania cel-shaded anime keyframe, bold clean ink lines, matching Image 1's exact character (`[CANON_CHAR]`) and Image 2's courtyard flagstones, arches, slate mist, and blood moon. CAMERA: 28mm dramatic low-angle (+18 degrees upward) full-body side-profile hero shot. Wet dark flagstones span the full bottom edge reflecting cool mist and faint crimson moonlight. SUBJECT: Solo hero crouched in a tight explosive athletic takeoff coil at x=36% facing RIGHT (+X) in crisp 3/4 side profile, coiled low to vault upward-right across the moonlit sky. RIGHT hand (foreground camera-side) swept slightly back holding STRICTLY ONE gnarled dark wooden twig wand with a small silver-violet spark at the tip; LEFT hand completely EMPTY open palm with spread fingers braced for launch. SKY &amp; DEPTH: Large luminous matte crimson Blood Moon high at x=64%, y=26% surrounded by wide clean drifting dark clouds for an upcoming aerial arc. Far right background (x=84-96%) deep behind distant misty stone aqueduct arches sits the colossal stitched orange-brown plush cat monster from Image 2 heavily veiled in cold blue-slate fog (amber X-button eye viewer-left, violet X-button eye viewer-right, sewn-shut mouth, olive patched sweater, brown saddle). Clean open sky around Monday, zero overlap between her hat and the giant cat, zero small floating cat, zero text, zero borders, zero rain.
- **Video prompt (`C2_M3`, `gemini-omni-1.2-flash`, `-i P2_C2_M3_2K.jpg`, `3s`, `1080p`):**
  > Use this image as the starting frame. 28mm dramatic low-angle (+18 degrees upward) full-body side-profile hero shot across wet dark flagstones under a large matte crimson Blood Moon; colossal Horlicks stays far right behind distant misty arches. `[CHAR_LOCK]` Ground-level whip-pan tracks right AND tilts smoothly upward keeping generous dark sky headroom above her witch hat (full body + hat well inside frame at apex!) as the misty arches glide past left. [0.0-0.38s] Immediate explosive takeoff straight out of her crouched takeoff coil diagonally upward-right (+35 degrees) off the damp stone, spraying fine mist droplets behind her boot. [0.38-1.38s] MOVE 3 — INVERTED MOON: Vault cleanly across the crimson Blood Moon into a dramatic graceful TILTED 120-135 DEGREE DIAGONAL AERIAL CRESCENT KICK — kicking boot high above her tilted head and sweeping cloak, body angled cleanly in crisp legible moon-backlit SIDE PROFILE against open dark sky (DO NOT clip her hat off the top edge, and DO NOT show a distorted frontal upside-down torso!). A razor-thin luminous rose-magenta and pale-silver crescent ribbon traces her kicking boot while her single gnarled twig wand trails clearly in her right hand and her left hand stays open and empty. [1.38-2.25s] Tuck out cleanly descending rightward-down with her tattered cloak sweeping gracefully behind her in crisp silhouette. [2.25-3.0s] Agile crouched forward glide-touchdown on wet flagstones splashing soft silver puddle ripples outward. `[STYLE_TAIL]` Sound design: sharp boot launch thud, airy spinning wind cut, bright magenta crescent arc whoosh, wet landing splash.

## 6. Clip `C3` — `M4 星躍` (Starlight Vault) + `M5 夜旋` (Midnight Cyclone)

- **Actual input used (single `-i` fed to Omni):** `P3_C3_M4M5_2K.jpg` (`gemini-3.1-flash-image`, `2.78 MB`)
- **References used to generate `P3` (NOT fed to Omni):**
  - *Plate-generator refs:* `Image 1 = LOCK` · `Image 2 = S01c` · `Image 3 = S01b`
  - *Choreography ref only (not passed to any model):* `05-starlight-vault` + `06-midnight-cyclone`
- **Outputs &amp; QA:**
  - `1080p` Gen-1 clip (`4s / 96f`, `9.31 MB`) ID: `v1_ChdFRE0xYTZqM0VaakxxZmtQMV9YYXlBVRIXRURNMWE2ajNFWmpMcWZrUDFfWGF5QVU`
  - Used in `v8.0`: `f008..f088` (`81f` @ `1.00×`) + **`3f` hold @ `f070`** (`pulse=0.09`, `shake=2.5px`) = `84f` (`3.50s`)

<div class="blog-stage-grid">
  <figure data-lightbox-src="/media/blog/monday-pv-v2/plates/p3-c3-m4m5.webp" data-lightbox-title="ACTUAL INPUT · P3 → C3" data-lightbox-desc="The only image file fed via -i to Omni 1.2 Flash for Clip C3.">
    <img src="/media/blog/monday-pv-v2/plates/p3-c3-m4m5.webp" alt="P3 start plate for C3" loading="lazy" decoding="async" />
    <figcaption><strong>Input:</strong> <code>P3</code> start plate</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/blender-moves/05-starlight-vault.gif" data-lightbox-title="DESIGN REF · 05 Starlight Vault (3D)" data-lightbox-desc="Human choreography reference only — not passed to image or video models.">
    <img src="/media/blog/monday-pv-v2/blender-moves/05-starlight-vault.gif" alt="Original 3D Starlight Vault reference" loading="lazy" decoding="async" />
    <figcaption><strong>3D ref:</strong> <code>05</code> Starlight Vault</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/blender-moves/06-midnight-cyclone.gif" data-lightbox-title="DESIGN REF · 06 Midnight Cyclone (3D)" data-lightbox-desc="Human choreography reference only — not passed to image or video models.">
    <img src="/media/blog/monday-pv-v2/blender-moves/06-midnight-cyclone.gif" alt="Original 3D Midnight Cyclone reference" loading="lazy" decoding="async" />
    <figcaption><strong>3D ref:</strong> <code>06</code> Midnight Cyclone</figcaption>
  </figure>
</div>

<div class="blog-stage-grid">
  <figure data-lightbox-src="/media/blog/monday-pv-v2/resources/qa-c3-1080p.webp" data-lightbox-title="OUTPUT QA · C3 1080p Gen-1 (6×4)" data-lightbox-desc="Final Gen-1 1080p contact sheet across all 96 frames.">
    <img src="/media/blog/monday-pv-v2/resources/qa-c3-1080p.webp" alt="C3 1080p Gen-1 6x4 contact sheet" loading="lazy" decoding="async" />
    <figcaption><strong>QA:</strong> <code>C3</code> <code>1080p</code> Gen-1</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/moves/04-xingyue-vault.gif" data-lightbox-title="OUTPUT · M4 星躍 Starlight Vault" data-lightbox-desc="Final v8.0 clip loop (f08..f42).">
    <img src="/media/blog/monday-pv-v2/moves/04-xingyue-vault.gif" alt="Final v8.0 Starlight Vault move GIF" loading="lazy" decoding="async" />
    <figcaption><strong>Output:</strong> M4 星躍 (<code>f08..f42</code>)</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/moves/05-yexuan-cyclone.gif" data-lightbox-title="OUTPUT · M5 夜旋 Midnight Cyclone" data-lightbox-desc="Final v8.0 clip loop (f48..f88).">
    <img src="/media/blog/monday-pv-v2/moves/05-yexuan-cyclone.gif" alt="Final v8.0 Midnight Cyclone move GIF" loading="lazy" decoding="async" />
    <figcaption><strong>Output:</strong> M5 夜旋 (<code>f48..f88</code>)</figcaption>
  </figure>
</div>

- **Plate prompt (`P3`, `gemini-3.1-flash-image`; refs `[LOCK, S01c, S01b]`):**
  > 16:9 dark nocturnal gothic Castlevania cel-shaded anime keyframe, bold clean ink lines, matching Image 1's exact character (`[CANON_CHAR]`) and Image 2's damp gothic courtyard palette. CAMERA: 35mm dynamic low-3/4 upward hero angle (+14 degrees pitch) tracking upward-right. Wet dark flagstones across lower foreground. SUBJECT: Positioned at x=42% mid-spring takeoff ascending diagonally upward-right (+X); right lace-up combat boot pressing firmly down onto a FLAT horizontal glowing pale-silver-and-violet arcane starlight glyph circle lying flush on the wet stone floor plane (strictly flat on floor, zero vertical pillars). RIGHT hand (camera-side foreground) raised forward-up holding STRICTLY ONE gnarled dark wooden twig wand glowing faintly silver; LEFT hand completely EMPTY open palm with spread fingers balancing behind. Crisp large 3/4 face (~16% of frame height) cleanly silhouetted against open cool blue-slate sky. BACKGROUND: Luminous crimson Blood Moon high upper-left (x=18%, y=18%); far-right mist-veiled stone arches hold the distant colossal stitched orange-brown plush cat monster (x=80-95%, heavily fogged, amber-left/violet-right X-buttons, sewn-shut mouth, olive sweater). Clean open cool sky behind Monday's black bob and hat, zero small floating cat, zero text, zero borders, zero rain.
- **Video prompt (`C3_M4M5`, `gemini-omni-1.2-flash`, `-i P3_C3_M4M5_2K.jpg`, `4s`, `1080p`):**
  > Use this image as the starting frame. 35mm ascending low-3/4 shot smoothly pushing in to a 50mm waist-up hero angle. Wet flagstones and the flat horizontal glowing starlight glyph circle anchor the bottom foreground; crimson Blood Moon high upper-left, colossal Horlicks veiled far right in cold slate mist. `[CHAR_LOCK]` [0.0-0.50s] Right boot compresses firmly onto the FLAT horizontal starlight glyph ring on the stone floor plane (strictly flat horizontal circle on the ground — zero vertical light beams or poles!). [0.50-1.25s] MOVE 4 — STARLIGHT VAULT: The flat floor glyph pulses a crisp expanding ring wave as Monday vaults smoothly diagonally upward-right (+X) into the open slate sky; camera cranes gently upward tracking her rise at dead-level 0 degrees roll. [1.25-1.95s] Graceful buoyant airborne arc with crisp silhouette against cool blue-slate clouds while the camera pushes smoothly closer (waist-up / knee-up, keeping her head large and crystal clear). [1.95-3.25s] MOVE 5 — MIDNIGHT CYCLONE: Translucent swirling slate-silver and rose-magenta wind ribbons helix cleanly AROUND her shoulders, hips, and billowing cloak — leaving a clear HOLLOW OPEN FRONT WINDOW so her sharp cel-shaded 3/4 face, glasses, and pointed hat remain 100% unobstructed and crisp against clean cool sky (subtle +7 degree bank unwinding smoothly to 0 degrees)! Her single right-hand twig wand traces upward cleanly above her hat crest; left hand stays empty and open. [3.25-4.0s] Cyclone ribbons peel outward and dissolve softly into mist while her wand holds cleanly poised high overhead. `[STYLE_TAIL]` Sound design: resonant rune ring chime, crisp boot takeoff, rushing helical cyclone wind, shimmering arcane sparks.

## 7. Clip `C4` — `M6 月蝕` (Moonrise Cleave) + `M7 落華` (Petal Tempest)

- **Actual input used (single `-i` fed to Omni):** `P4_C4_M6M7_2K.jpg` (`gemini-3.1-flash-image`, `2.78 MB`)
- **References used to generate `P4` (NOT fed to Omni):**
  - *Plate-generator refs:* `Image 1 = LOCK` · `Image 2 = S01b` · `Image 3 = S01c`
  - *Choreography ref only (not passed to any model):* `07-moonrise-cleave` *(`M7 落華` originated inside Fight 1's Omni petal sweep — no standalone 3D clip.)*
- **Outputs &amp; QA:**
  - `1080p` Gen-1 clip (`3s / 72f`, `8.28 MB`) ID: `v1_ChdTRE0xYTlhNE5iNm42OTRQczZiRXdBZxIXU0RNMWE5YTROYjZuNjk0UHM2YkV3QWc`
  - Used in `v8.0`: `f006..f066` (`61f` @ `1.00×`) + **`4f` hold @ `f026`** (`pulse=0.11`, `shake=3.0px`) = `65f` (`2.71s`)

<div class="blog-stage-grid">
  <figure data-lightbox-src="/media/blog/monday-pv-v2/plates/p4-c4-m6m7.webp" data-lightbox-title="ACTUAL INPUT · P4 → C4" data-lightbox-desc="The only image file fed via -i to Omni 1.2 Flash for Clip C4.">
    <img src="/media/blog/monday-pv-v2/plates/p4-c4-m6m7.webp" alt="P4 start plate for C4" loading="lazy" decoding="async" />
    <figcaption><strong>Input:</strong> <code>P4</code> start plate</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/blender-moves/07-moonrise-cleave.gif" data-lightbox-title="DESIGN REF · 07 Moonrise Cleave (3D)" data-lightbox-desc="Human choreography reference only — not passed to image or video models.">
    <img src="/media/blog/monday-pv-v2/blender-moves/07-moonrise-cleave.gif" alt="Original 3D Moonrise Cleave reference" loading="lazy" decoding="async" />
    <figcaption><strong>3D ref:</strong> <code>07</code> Moonrise Cleave</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/resources/qa-c4-1080p.webp" data-lightbox-title="OUTPUT QA · C4 1080p Gen-1 (4×3)" data-lightbox-desc="Final Gen-1 1080p contact sheet across all 72 frames.">
    <img src="/media/blog/monday-pv-v2/resources/qa-c4-1080p.webp" alt="C4 1080p Gen-1 4x3 contact sheet" loading="lazy" decoding="async" />
    <figcaption><strong>QA:</strong> <code>C4</code> <code>1080p</code> Gen-1</figcaption>
  </figure>
</div>

<div class="blog-stage-grid">
  <figure data-lightbox-src="/media/blog/monday-pv-v2/moves/06-yueshi-cleave.gif" data-lightbox-title="OUTPUT · M6 月蝕 Moonrise Cleave" data-lightbox-desc="Final v8.0 clip loop (f06..f33).">
    <img src="/media/blog/monday-pv-v2/moves/06-yueshi-cleave.gif" alt="Final v8.0 Moonrise Cleave move GIF" loading="lazy" decoding="async" />
    <figcaption><strong>Output:</strong> M6 月蝕 (<code>f06..f33</code>)</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/moves/07-luohua-tempest.gif" data-lightbox-title="OUTPUT · M7 落華 Petal Tempest" data-lightbox-desc="Final v8.0 clip loop (f31..f66). No standalone 3D clip.">
    <img src="/media/blog/monday-pv-v2/moves/07-luohua-tempest.gif" alt="Final v8.0 Petal Tempest move GIF" loading="lazy" decoding="async" />
    <figcaption><strong>Output:</strong> M7 落華 (<code>f31..f66</code>)</figcaption>
  </figure>
</div>

- **Plate prompt (`P4`, `gemini-3.1-flash-image`; refs `[LOCK, S01b, S01c]`):**
  > 16:9 dark nocturnal gothic Castlevania cel-shaded anime keyframe, bold clean ink lines, matching Image 2's sharp cel face/ink quality and Image 1's exact character (`[CANON_CHAR]`), inside Image 3's moody blue-slate nocturnal courtyard. CAMERA: 35mm dynamic 3/4 knee-up / mid-shin combat hero shot (+10 degrees pitch), shallow depth of field. Uncluttered dark wet flagstones occupy the bottom 20%. SUBJECT: Hero positioned at x=48% facing slightly RIGHT (+X), head large (~18% of frame height) and razor crisp. Loaded dramatic overhead cleave apex: body coiled slightly sideways, RIGHT hand (foreground) raised high above and behind her hat holding STRICTLY ONE gnarled dark wooden twig wand trailing a thin razor-sharp crescent arc of pale silver-crimson light; LEFT hand dropped low-left, completely EMPTY open palm with spread fingers for counterbalance. BACKGROUND: Pale cool blue-slate fog gap directly behind her dark hat and short bob for crisp separation; softly blurred stone arches behind her. Strictly solo hero, zero giant plush monster behind her head, zero small floating cats, zero petals yet, zero text, zero borders, zero rain.
- **Video prompt (`C4_M6M7`, `gemini-omni-1.2-flash`, `-i P4_C4_M6M7_2K.jpg`, `3s`, `1080p`):**
  > Use this image as the starting frame. 35mm dynamic 3/4 knee-up / mid-shin hero shot in the misty gothic stone courtyard (strictly solo hero, pale blue-slate mist behind her dark hat and short bob, zero giant plush monster behind her head). `[CHAR_LOCK]` [0.0-0.42s] Sharp athletic weight load: steps forward-right dropping slightly into a dynamic fighting stance as pale silver-crimson light sharpens along her raised single right-hand twig wand overhead. [0.42-1.15s] MOVE 6 — MOONRISE CLEAVE: Explosive diagonal downward cleave sweeping upper-left to lower-right with her single right-hand twig wand, carving a razor-bright curved crescent moon-slash ribbon across the foreground! Brief crisp +9 degree camera tilt-snap unwinding cleanly to 0 degrees; EMPTY open left hand pulls cleanly back for counterbalance. [1.15-2.35s] MOVE 7 — PETAL TEMPEST: The fading slash arc directly erupts and shatters into a swirling billowing stream of delicate pale ivory and muted rose-crimson arcane petals sweeping gracefully left-to-right across the lower courtyard and BEHIND her torso/shoulders (keep petals below chin level and behind her silhouette so her sharp glasses and face stay 100% unobstructed!). Gentle slight camera pull-back. [2.35-3.0s] Petals thin out gracefully drifting rightward across cool misty air as Monday holds a poised fierce gaze forward-right. `[STYLE_TAIL]` Sound design: razor diagonal slash chime, deep cloth whip, soft cascading chime-rustle of swirling arcane petals.

## 8. Clip `C5` — `M8a 凝輝` (Daylight Gather · *Ma* Stillness)

- **Actual input used (single `-i` fed to Omni):** `P5_C5_M8A_2K.jpg` (`gemini-3.1-flash-image`, `2.42 MB`)
- **References used to generate `P5` (NOT fed to Omni):**
  - *Plate-generator refs (2 refs only — no `S01c`):* `Image 1 = LOCK` · `Image 2 = S01b`
  - *Choreography ref:* None *(original `Ma` stillness beat created for `v8.0`)*
- **Outputs &amp; QA:**
  - `1080p` Gen-1 clip (`3s / 72f`, `4.33 MB`) ID: `v1_ChdTak0xYTktdUtMUEE0dDRQNHZTNGdRZxIXU2pNMWE5LXVLTFBBNHQ0UDR2UzRnUWc`
  - Used in `v8.0`: `f004..f071` (`68f` @ `1.00×`) + **`5f` static `Ma` freeze @ `f071`** (no flash, no shake; 2-stage LPF dip + rising `38–54 Hz` sub-drone) = `73f` (`3.04s`)

<div class="blog-stage-grid">
  <figure data-lightbox-src="/media/blog/monday-pv-v2/plates/p5-c5-m8a.webp" data-lightbox-title="ACTUAL INPUT · P5 → C5" data-lightbox-desc="The only image file fed via -i to Omni 1.2 Flash for Clip C5.">
    <img src="/media/blog/monday-pv-v2/plates/p5-c5-m8a.webp" alt="P5 start plate for C5" loading="lazy" decoding="async" />
    <figcaption><strong>Input:</strong> <code>P5</code> start plate</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/resources/qa-c5-1080p.webp" data-lightbox-title="OUTPUT QA · C5 1080p Gen-1 (4×3)" data-lightbox-desc="Final Gen-1 1080p contact sheet across all 72 frames.">
    <img src="/media/blog/monday-pv-v2/resources/qa-c5-1080p.webp" alt="C5 1080p Gen-1 4x3 contact sheet" loading="lazy" decoding="async" />
    <figcaption><strong>QA:</strong> <code>C5</code> <code>1080p</code> Gen-1</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/moves/08-ninghui-gather.gif" data-lightbox-title="OUTPUT · M8a 凝輝 Daylight Gather" data-lightbox-desc="Final v8.0 clip loop (f26..f71).">
    <img src="/media/blog/monday-pv-v2/moves/08-ninghui-gather.gif" alt="Final v8.0 Daylight Gather move GIF" loading="lazy" decoding="async" />
    <figcaption><strong>Output:</strong> M8a 凝輝 (<code>f26..f71</code>)</figcaption>
  </figure>
</div>

- **Plate prompt (`P5`, `gemini-3.1-flash-image`; refs `[LOCK, S01b]`):**
  > 16:9 dark nocturnal gothic Castlevania cel-shaded anime close-up portrait, bold clean ink lines, matching Image 2's exact crisp cel face/glasses rendering and Image 1's exact character (`[CANON_CHAR]`). CAMERA: 85mm dead-level tight chest-and-shoulders-up portrait (head occupies ~32% of frame height, sharp focus, dead-calm cinema composure). SUBJECT: Centered slightly left at x=46%, facing 3/4 toward camera-right (+X). Both eyes wide OPEN behind round wire-rimmed glasses with calm fierce deadpan intensity, subtle cool moonlight glint along one glass rim, short chin-length black bob still and crisp, pointed black felt witch hat with round brass 'M' disc and tiny cross charm on bent tip, unbelted dark charcoal plaid collar &amp; plain diagonal brown crossbody strap across dark cloak clasp. RIGHT hand raised softly near upper-right edge holding the top tip of STRICTLY ONE gnarled wooden twig wand catching a few delicate floating warm pale-gold and cool silver luminous dust motes. Calm cold blue-slate sky bokeh behind her with gentle drifting mist; ONE tiny pale ivory petal drifting soft-focus near the far-left foreground edge. Zero giant plush monster edges overlapping her hat or face, zero small floating cat, zero warm orange dawn light (still cool dark pre-dawn slate night!), zero text, zero borders, zero rain.
- **Video prompt (`C5_M8A`, `gemini-omni-1.2-flash`, `-i P5_C5_M8A_2K.jpg`, `3s`, `1080p`):**
  > Use this image as the starting frame. 85mm dead-level tight chest-and-shoulders-up cinematic portrait ('Ma' stillness breath before the climax) — pitch 0 degrees, roll 0 degrees, pure composure, creamy cold blue-slate sky bokeh behind her. `[CHAR_LOCK]` Camera executes only an ultra-subtle slow 1-2% micro push-in — zero shakes, zero whips, zero zoom jumps! [0.0-0.90s] Dead-calm silent inhale: a single tiny pale ivory petal drifts softly left-to-right far out of focus near the foreground lens edge. Monday's chest rises calmly once; her open cool eyes stay razor steady behind her round glasses, short bob hair barely stirring in the hushed night air. [0.90-2.15s] MOVE 8a — DAYLIGHT GATHER: Delicate fine pale-gold and cool silver luminous dust motes drift slowly INWARD from the cold dark slate mist directly toward her raised single right-hand twig wand tip, casting an understated soft warm golden rim glow along her cheekbones, glasses rim, and brass 'M' hat disc while the surrounding courtyard remains cool dark slate night. [2.15-3.0s] Pure taut stillness poise right before detonation — eyes locked dead-steady, wand tip radiating a tight calm compact golden ember (do NOT explode yet!). `[STYLE_TAIL]` Sound design: faint hushed night wind fading into a delicate high shimmering crystalline charge hum.

## 9. Clip `C6` — `M8b 破曉` (Noonbreak / *Dayrise* Climax)

- **Actual input used (single `-i` fed to Omni):** `P6_C6_M8B_2K.jpg` (`gemini-3.1-flash-image`, `2.83 MB`)
- **References used to generate `P6` (NOT fed to Omni):**
  - *Plate-generator refs:* `Image 1 = LOCK` · `Image 2 = S01c` · `Image 3 = S01b`
  - *Choreography ref only (not passed to any model):* `08-noonbreak-impact`
- **Outputs &amp; QA:**
  - `1080p` Gen-1 clip (`3s / 72f`, `8.10 MB`) ID: `v1_ChdTek0xYTVyTEZNdWo0dDRQd29PVHVBYxIXU3pNMWE1ckxGTXVqNHQ0UHdvT1R1QWM`
  - Used in `v8.0`: `f004..f071` (`68f` @ `1.00×`, last `14f` cross-dissolve into `S11_CU`) + **`5f` hold @ `f026`** (`pulse=0.14` warm, `shake=3.5px`) = `73f` (`3.04s`)

<div class="blog-stage-grid">
  <figure data-lightbox-src="/media/blog/monday-pv-v2/plates/p6-c6-m8b.webp" data-lightbox-title="ACTUAL INPUT · P6 → C6" data-lightbox-desc="The only image file fed via -i to Omni 1.2 Flash for Clip C6.">
    <img src="/media/blog/monday-pv-v2/plates/p6-c6-m8b.webp" alt="P6 start plate for C6" loading="lazy" decoding="async" />
    <figcaption><strong>Input:</strong> <code>P6</code> start plate</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/blender-moves/08-noonbreak-impact.gif" data-lightbox-title="DESIGN REF · 08 Noonbreak Impact (3D)" data-lightbox-desc="Human choreography reference only — not passed to image or video models.">
    <img src="/media/blog/monday-pv-v2/blender-moves/08-noonbreak-impact.gif" alt="Original 3D Noonbreak Impact reference" loading="lazy" decoding="async" />
    <figcaption><strong>3D ref:</strong> <code>08</code> Noonbreak Impact</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/resources/qa-c6-1080p.webp" data-lightbox-title="OUTPUT QA · C6 1080p Gen-1 (4×3)" data-lightbox-desc="Final Gen-1 1080p contact sheet across all 72 frames.">
    <img src="/media/blog/monday-pv-v2/resources/qa-c6-1080p.webp" alt="C6 1080p Gen-1 4x3 contact sheet" loading="lazy" decoding="async" />
    <figcaption><strong>QA:</strong> <code>C6</code> <code>1080p</code> Gen-1</figcaption>
  </figure>
</div>

<figure class="story-plate" data-lightbox-src="/media/blog/monday-pv-v2/moves/09-poxiao-noonbreak.gif" data-lightbox-title="OUTPUT · M8b 破曉 Noonbreak / Dayrise" data-lightbox-desc="Final v8.0 climax loop (f04..f56).">
  <img src="/media/blog/monday-pv-v2/moves/09-poxiao-noonbreak.gif" alt="Final v8.0 Noonbreak / Dayrise climax GIF" loading="lazy" decoding="async" />
  <figcaption><strong>Output:</strong> M8b 破曉 · Noonbreak / Dayrise (<code>f04..f56</code>)</figcaption>
</figure>

- **Plate prompt (`P6`, `gemini-3.1-flash-image`; refs `[LOCK, S01c, S01b]`):**
  > 16:9 dark nocturnal gothic Castlevania cel-shaded anime monumental wide keyframe, bold clean ink lines, matching Image 1's exact character (`[CANON_CHAR]`) and Image 2's gothic aqueduct courtyard architecture, flagstones, crimson moon, and giant plush monster. CAMERA: 24mm dramatic low-angle (+15 degrees pitch) dead-level wide heroic composite establishing shot. Grounded continuous damp dark flagstones span the entire foreground reflecting pale mist and golden wand shimmer; towering stone aqueduct arches stand grounded on left and right receding into cool slate night fog. SUBJECT (exact giant-to-human scale composite): Monday stands planted firmly at x=44% facing 3/4 RIGHT (+X) at ~68% frame height, boots anchored solid on wet flagstones, tattered dark cloak billowing softly outward. RIGHT arm thrust straight skyward holding STRICTLY ONE gnarled dark wooden twig wand whose tip glows with an intense compact golden-white starlight core (pre-detonation tension, keeping the courtyard still dark blue-slate!); LEFT hand completely EMPTY open palm lowered cleanly to her left side. Crisp dark backlit rim-lit cel silhouette with sharp brass 'M' hat disc and clear short bob. BACKGROUND: Large matte crimson Blood Moon high upper-left (x=18%, y=20%). Far right background (x=74-90%) towering behind the misty stone aqueduct arches stands the colossal stitched orange-brown plush cat monster from Image 2 (amber X-button eye viewer-left, violet X-button eye viewer-right, ear V-notch viewer-left, sewn-shut mouth, olive patched sweater, brown saddle) dimly rim-lit and heavily veiled in cool mist so zero overlap with Monday's body or wand. Strictly zero small floating cat, zero explosion dome yet (just the compact intense golden core spark at wand tip!), zero text, zero borders, zero rain.
- **Video prompt (`C6_M8B`, `gemini-omni-1.2-flash`, `-i P6_C6_M8B_2K.jpg`, `3s`, `1080p`):**
  > Use this image as the starting frame. 24mm dramatic low-angle (+15 degrees pitch) dead-level monumental wide heroic climax shot in the flooded gothic aqueduct courtyard. Grounded wet flagstones span the full foreground; blood-crimson moon upper-left; colossal Horlicks towers behind the left misty stone arches (keep exact scale, amber X-eye viewer-left, violet X-eye viewer-right, ear V-notch viewer-left, sewn-shut mouth, olive sweater, NO lantern); Monday stands solid on the right thrusting her single twig wand skyward. `[CHAR_LOCK]` Steady slow cinematic dolly-out (~1.5m backward, 0 degrees roll) framing the expanding explosion across the entire courtyard! [0.0-0.40s] Brief crisp pre-ignition pressure pulse around the blazing golden starlight core at her raised wand tip; boots anchored rock-solid on damp stone, cloak rippling slightly inward. [0.40-1.25s] MOVE 8b — NOONBREAK DAYRISE: A colossal translucent golden-white luminous hemisphere energy dome and wide horizontal Mach vapor ring erupt explosively outward FROM BEHIND Monday's body plane (+depth) across the wet stone ruins, blowing mist and fine stone droplets radially outward while keeping Monday's dark backlit rim-lit cel silhouette RAZOR CRISP (strictly ONE wand held skyward in RIGHT hand, empty open LEFT hand lowered at her side!). Behind the left arches, mist-veiled colossal Horlicks braces back slightly against the luminous shockwave. [1.25-2.35s] The radiant golden dome expands smoothly high past the stone arches, breaking into drifting warm pale-gold dawn mist and soft upward embers bathing the dark courtyard in tranquil early-morning light — NO pure white blank screen, NO monochrome flash, NO shrinking character! [2.35-3.0s] Gentle glowing mist settles gracefully across the glistening flagstones. `[STYLE_TAIL]` Sound design: deep sub-bass pressure drop, colossal resonant booming dome ignition, rushing radial wind wave settling into warm shimmering dawn hum.

## 10. Reused Non-Combat Bookends (`$0` in `v8.0`)

- `S00_AERIAL_6s_1080p` (from `v7.0`) · `S01a_3s_1080p` (from `v7.0`, boots) · `S01b_3s_v7_4` (glint) · `S01c_3s_v7_4` (wide reveal + Kopi leap UP-LEFT) · `S11_CU_3s_v7_4` (dawn close-up) · `S11_KOPI_3s_v7_4` (Kopi return + blink)

Back to the story: **[Rebuilding Monday's Character Intro PV →](/blog/rebuilding-monday-character-intro-v2/)** · **[Watch in Short Films →](/films/?film=monday-yaoyi-daylight-saintess-pv)** · **[Monday Character Profile →](/characters/monday/)**
