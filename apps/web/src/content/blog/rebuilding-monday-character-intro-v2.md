---
title: "Rebuilding Monday's Character Intro PV"
subtitle: "Why chaining AI video broke at 1080p — and how standalone shots at 1.00× speed fixed it"
date: "Dec 31, 2026"
summary: "Version 2 of Monday's character intro (曜一 · 白晝聖女) expands the first 20-second PV into a 53-second dual-track 1080p showcase with all eight moves and a poem epilogue. Along the way, chained video extensions degraded sharpness at 1080p, wide shots melted faces mid-spin, and cutting back to standalone Gen-1 shots at natural 1.00× speed with crisp pauses finally solved it."
cover: "blog/monday-pv-v2/cover-dayrise-v8.webp"
coverThumb: "films/monday-yaoyi-daylight-saintess-pv-poster.webp"
coverAspect: "16 / 9"
tags: ["Monday", "Character Intro", "Version 2", "Making-Of"]
relatedFilmHref: "/films/?film=monday-yaoyi-daylight-saintess-pv"
relatedFilmLabel: "Watch 曜一 · 白晝聖女 PV (0:53) →"
relatedScriptHref: "/films/monday-yaoyi-daylight-saintess-pv/script/"
relatedScriptLabel: "Prompts, Inputs & Artifacts →"
relatedGalleryHref: "/characters/monday/"
relatedGalleryLabel: "Monday Character Profile →"
featured: true
order: 4
---

Here is the rebuilt 53-second character intro for Monday (**`曜一 · 白晝聖女`**), rendered natively at `1080p` (`24 fps`) with both Mandarin and English audio tracks, all eight moves, and a *Dreams in Dark* epilogue.

<figure class="blog-video-wrap">
<div class="blog-video">
<button type="button" class="theater-poster-btn" data-blog-yt="bWAPFguy5bI" aria-label="Play 曜一 · 白晝聖女 — Character Intro PV v2 (0:53)">
<img src="/media/films/monday-yaoyi-daylight-saintess-pv-poster.webp" alt="Monday standing crisp in front of a glowing golden Dayrise energy dome and giant Horlicks behind gothic stone arches" loading="eager" decoding="async" />
<span class="play-overlay"><span class="play-icon" aria-hidden="true">▶</span></span>
</button>
</div>
<figcaption>曜一 · 白晝聖女 — Character Intro PV v2 (0:53, 1080p) · use YouTube's gear icon (<strong>Audio track</strong>) to toggle Mandarin &amp; English · <a href="/films/?film=monday-yaoyi-daylight-saintess-pv">Open in Films</a> · <a href="https://youtu.be/bWAPFguy5bI" target="_blank" rel="noopener noreferrer">YouTube ↗</a> · <a href="/lab/#motion-pv-lab">Motion Lab Notes</a></figcaption>
</figure>

> **Note — Version 2:** This article covers **Version 2** of Monday's character intro PV (expanding the original 20-second `720p` cut into a 53-second dual-track `1080p` showcase). For the original Pexels stick-figure experiment that started this pipeline, read **[Part 1: How I Built a 30-Second Anime Fight Scene for Under $5 →](/blog/how-i-built-a-30-second-anime-fight-scene-for-under-5/)**.

## 1. What We Wanted Version 2 to Be

In **[Part 1](/blog/how-i-built-a-30-second-anime-fight-scene-for-under-5/)**, the goal was simply proving that a solo witch could throw crisp martial-arts kicks without losing her glasses or hat. It ran 20 seconds in `720p`, leaned on a rented cloud GPU, and looped cleanly around three moves.

For **Version 2**, I wanted something closer to a real dark-anime character intro:
- A quiet aerial cold open before the classic anime triptych entrance (boots, glasses glint, wide reveal).
- Her **full eight-move routine** (`月牙` Crescent Arc through `破曉` Noonbreak), skipping dodges and filler sidesteps.
- **Both languages in one upload** — Mandarin (`曜一 · 白晝聖女`, using an archaic term for the first day of the week paired with *"Daylight Saintess"*) and English (`Monday · The Daylight Witch`) — plus matching `.srt` captions.
- A proper ending beat tying straight into [*Dreams in Dark*](/films/?film=dreams-in-dark), with Horlicks towering behind misty stone arches and Kopi silently rejoining her hat at dawn.
- A clean **5-second dark tail** after the credits so YouTube's End Screen buttons never sit on top of artwork or text.

## 2. What Went Wrong Along the Way

Getting from rough `360p` drafts to a clean `1080p` master took way more detective work than expected. Almost every ugly artifact turned out to come from one of four traps:

### A. Chaining AI video degraded `1080p` quality badly
In `360p` drafts, extending one video clip three times in a row looked fine because the lower resolution hid small texture errors. At `1080p`, each chained extension re-processed earlier seconds through the video enhancer again — multiplying edge ringing and noise until the `1080p` render actually looked *worse* than `360p`.

Even when I stopped using conversation chaining and just fed the last frame of Clip 1 as the starting image of Clip 2 (and Clip 2 into Clip 3), the AI's sharpening pass stacked three times on the exact same background. Measuring a completely still stone arch with zero movement showed edge contrast jumping from gentle painted lines to nearly **2.7× harsher** by the third clip, leaving crunchy bright halos around Monday's hat, glasses, and Horlicks's stitches between `15s` and `19s`.

<figure class="story-plate story-plate--wide" data-lightbox-src="/media/blog/monday-pv-v2/before-after-sharpening-halos.webp" data-lightbox-title="Generational Over-Sharpening (T1 vs T3)" data-lightbox-desc="Same courtyard across chained 1080p generations: soft hand-drawn ink in clip 1 (left) vs. crunchy bright/dark halos around the arches, glasses, and stitches by clip 3 (right).">
  <img src="/media/blog/monday-pv-v2/before-after-sharpening-halos.webp" alt="Side-by-side 1:1 crop comparing soft ink lines in generation 1 against over-sharpened halo ringing in generation 3" loading="lazy" decoding="async" />
  <figcaption>Zoomed 1:1 check of the exact same stone arch and cast: gentle cel ink in clip 1 (left) vs. compounded halo sharpening by clip 3 (right).</figcaption>
</figure>

### B. Wide shots + ambitious acrobatics broke faces
Keeping the entire courtyard in one continuous wide shot meant Monday's face was only about **85 pixels tall**. At `1080p`, the video model struggled whenever a small head moved quickly, turned completely away, bent low against Horlicks's jaw, or flipped upside down:
- Around **9 seconds**, cutting straight into a recovering start frame smeared her face and teleported Kopi across the sky.
- At **11 seconds**, a fast 360° back-facing roundhouse spin temporarily erased her hat and melted her face.
- At **12 seconds**, an upside-down aerial flip warped her torso, hands, and skirt — and briefly gave her **two wands** at `18.5s`.

Worse, my earlier **speed-ramping and slow-motion edits** stalled right on top of the smeared frames, making viewers stare directly at the worst moments.

<figure class="story-plate story-plate--wide" data-lightbox-src="/media/blog/monday-pv-v2/before-after-spin-face.webp" data-lightbox-title="Wide 360° Spin vs. Medium 180° Pivot" data-lightbox-desc="Comparing the earlier wide 360-degree spin (melted face and vanished hat, left) against the Version 2 standalone medium-shot 180-degree half-pivot (right).">
  <img src="/media/blog/monday-pv-v2/before-after-spin-face.webp" alt="Before and after side-by-side comparison showing a smeared face during the wide 360-degree spin versus a razor-sharp cel-shaded face during the medium-shot 180-degree pivot" loading="lazy" decoding="async" />
  <figcaption>Left: the wide-shot 360° spin from the earlier cut. Right: switching to a closer standalone shot with a safer 180° half-pivot kept Monday's face, glasses, and hat crisp.</figcaption>
</figure>

### C. Wrong tools and messy references poisoned consistency
- **3D motion guides (`Wan VACE`)** worked nicely for trajectories in [Part 1](/blog/how-i-built-a-30-second-anime-fight-scene-for-under-5/), but for this multi-move dark-mist showcase they leaked grey mannequin patches and extra weapons onto the 2D art — so I retired them here and returned to pure 2D keyframes (leaving the rented cloud GPU completely shut off at `$0/hr`).
- **Bright cream-paper turnaround crops** confused the video model's lighting and proportions, briefly making Monday read younger and drawn by a different studio.
- **Over-busy accessories** (waist belts, dangling bone strings, extra pouches) and an abandoned "leap into the stratosphere" climax gave the AI too many loose parts to track between shots.
- **Heavy post-FX backfired:** crimson-bordered black-and-white flash frames, harsh shakes, and dead-silent music cutouts broke the flow rather than boosting impact.

### D. Four sneaky little traps
1. **Negative text leaks:** writing *"NO CAT"* near clothing instructions caused the image model to literally paint `"STRICTLY NO CAT"` along the underside of Monday's hat brim.
2. **Mandarin TTS misreads:** short isolated 2-character Traditional Chinese move names under a `zh-TW` tag tripped Japanese-style pronunciations — switching the TTS text to Simplified Chinese with a brief repeat-and-slice fixed them cleanly.
3. **YouTube dual-audio surprises:** embedding two audio streams inside a single MP4 does not give viewers a toggle — YouTube keeps only the first stream. Fortunately, Multi-language Audio is enabled on the channel, so uploading the English audio track separately on the same video worked cleanly without re-uploading.
4. **Dark outro color mismatch:** FFmpeg's default generated dark frame shifted slightly darker than the fading credits because of color-matrix conversion. Piping raw RGB frames through the exact same BT.709 encoder matched the closing shade seamlessly.

## 3. From the Original 3D Move Library to Final 2D Anime

### Original 3D Move Library (Reverse-Engineered from Fight 1)

Before rebuilding Version 2 in pure 2D, I reverse-engineered the original Fight 1 clip into nine standalone rigged 3D moves inside Blender (`amber` = right limbs, `cyan` = left limbs, `magenta` = magic arc) so every kick, vault, and ground slam could be studied frame by frame — click any GIF to inspect it larger. (`Flash-Step Evade` and `Daylight Guard` were skipped in the Version 2 PV to keep it focused on offensive moves.)

<div class="blog-stage-grid">
  <figure data-lightbox-src="/media/blog/monday-pv-v2/blender-moves/01-crescent-arc.gif" data-lightbox-title="3D Library · 01 Crescent Arc (Kick)" data-lightbox-desc="Original Blender study reverse-engineered from Fight 1: spring-coil duck into a high right-leg crescent snap kick.">
    <img src="/media/blog/monday-pv-v2/blender-moves/01-crescent-arc.gif" alt="3D Blender mannequin performing Crescent Arc kick with magenta arc" loading="lazy" decoding="async" />
    <figcaption>01 · Crescent Arc (Kick)</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/blender-moves/02-flash-step-evade.gif" data-lightbox-title="3D Library · 02 Flash-Step Evade (Skipped in v2)" data-lightbox-desc="Low forward rocket-heel burst dash from the original Fight 1 study (omitted in v2 PV to keep the showcase continuous).">
    <img src="/media/blog/monday-pv-v2/blender-moves/02-flash-step-evade.gif" alt="3D Blender mannequin performing low Flash-Step Evade dash" loading="lazy" decoding="async" />
    <figcaption>02 · Flash-Step Evade <em>(skipped)</em></figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/blender-moves/03-twilight-roundhouse.gif" data-lightbox-title="3D Library · 03 Twilight Roundhouse (Kick)" data-lightbox-desc="Flat 90° horizontal right-leg side/roundhouse kick inside a full magenta halo.">
    <img src="/media/blog/monday-pv-v2/blender-moves/03-twilight-roundhouse.gif" alt="3D Blender mannequin performing horizontal Twilight Roundhouse kick" loading="lazy" decoding="async" />
    <figcaption>03 · Twilight Roundhouse (Kick)</figcaption>
  </figure>
</div>

<div class="blog-stage-grid">
  <figure data-lightbox-src="/media/blog/monday-pv-v2/blender-moves/04-inverted-moonflip.gif" data-lightbox-title="3D Library · 04 Inverted Moonflip (Aerial)" data-lightbox-desc="Upside-down backflip flash-kick splitting legs wide inside a blazing scythe arc.">
    <img src="/media/blog/monday-pv-v2/blender-moves/04-inverted-moonflip.gif" alt="3D Blender mannequin performing upside-down Inverted Moonflip aerial kick" loading="lazy" decoding="async" />
    <figcaption>04 · Inverted Moonflip (Aerial)</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/blender-moves/05-starlight-vault.gif" data-lightbox-title="3D Library · 05 Starlight Vault (Aerial)" data-lightbox-desc="Mid-air tucked-knee leap leveling the twig wand forward.">
    <img src="/media/blog/monday-pv-v2/blender-moves/05-starlight-vault.gif" alt="3D Blender mannequin performing mid-air Starlight Vault leap" loading="lazy" decoding="async" />
    <figcaption>05 · Starlight Vault (Aerial)</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/blender-moves/06-midnight-cyclone.gif" data-lightbox-title="3D Library · 06 Midnight Cyclone (Kick)" data-lightbox-desc="Full 360° airborne back-spin whip-kick with clear limb separation.">
    <img src="/media/blog/monday-pv-v2/blender-moves/06-midnight-cyclone.gif" alt="3D Blender mannequin performing airborne 360 Midnight Cyclone spin kick" loading="lazy" decoding="async" />
    <figcaption>06 · Midnight Cyclone (Kick)</figcaption>
  </figure>
</div>

<div class="blog-stage-grid">
  <figure data-lightbox-src="/media/blog/monday-pv-v2/blender-moves/07-moonrise-cleave.gif" data-lightbox-title="3D Library · 07 Moonrise Cleave (Aerial)" data-lightbox-desc="Soaring vertical leap drawing a wide overhead magenta wand arc.">
    <img src="/media/blog/monday-pv-v2/blender-moves/07-moonrise-cleave.gif" alt="3D Blender mannequin performing overhead Moonrise Cleave arc" loading="lazy" decoding="async" />
    <figcaption>07 · Moonrise Cleave (Aerial)</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/blender-moves/08-noonbreak-impact.gif" data-lightbox-title="3D Library · 08 Noonbreak Impact (Finisher)" data-lightbox-desc="Grounded split-squat smash inside an expanding 3D dome shockwave.">
    <img src="/media/blog/monday-pv-v2/blender-moves/08-noonbreak-impact.gif" alt="3D Blender mannequin slamming down inside Noonbreak dome shockwave" loading="lazy" decoding="async" />
    <figcaption>08 · Noonbreak Impact (Finisher)</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/blender-moves/09-daylight-guard.gif" data-lightbox-title="3D Library · 09 Daylight Guard (Stance, Skipped in v2)" data-lightbox-desc="Low wide athletic split-lunge guard stance with twig wand leveled forward.">
    <img src="/media/blog/monday-pv-v2/blender-moves/09-daylight-guard.gif" alt="3D Blender mannequin holding low Daylight Guard lunge stance" loading="lazy" decoding="async" />
    <figcaption>09 · Daylight Guard <em>(stance)</em></figcaption>
  </figure>
</div>

### Final Version 2 (v8.0) Moves in Motion

Every beat below loops directly from the standalone `1.00×` Gen-1 `1080p` clips in the finished film — click any GIF to open it larger.

<div class="blog-stage-grid">
  <figure data-lightbox-src="/media/blog/monday-pv-v2/moves/01-yueya-crescent.gif" data-lightbox-title="1. 月牙 · Crescent Arc" data-lightbox-desc="C1 (Gen-1): diagonal-horizontal silver-violet wand slash sweeping left-to-right.">
    <img src="/media/blog/monday-pv-v2/moves/01-yueya-crescent.gif" alt="Monday performing Crescent Arc, sweeping a silver-violet wand slash across the misty courtyard" loading="lazy" decoding="async" />
    <figcaption>1. 月牙 · Crescent Arc</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/moves/02-muxuan-roundhouse.gif" data-lightbox-title="2. 暮旋 · Twilight Roundhouse" data-lightbox-desc="C1 (Gen-1): safer 180° half-pivot keeping Monday's face crisp into a wide rose-magenta roundhouse ring.">
    <img src="/media/blog/monday-pv-v2/moves/02-muxuan-roundhouse.gif" alt="Monday pivoting cleanly into Twilight Roundhouse kick carving a glowing rose-magenta ring" loading="lazy" decoding="async" />
    <figcaption>2. 暮旋 · Twilight Roundhouse</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/moves/03-niyue-inverted.gif" data-lightbox-title="3. 逆月 · Inverted Moon" data-lightbox-desc="C2 (Gen-1): moon-backlit diagonal side-profile aerial kick crossing the crimson blood moon.">
    <img src="/media/blog/monday-pv-v2/moves/03-niyue-inverted.gif" alt="Monday leaping in a moon-backlit side-profile Inverted Moon kick across the crimson blood moon" loading="lazy" decoding="async" />
    <figcaption>3. 逆月 · Inverted Moon</figcaption>
  </figure>
</div>

<div class="blog-stage-grid">
  <figure data-lightbox-src="/media/blog/monday-pv-v2/moves/04-xingyue-vault.gif" data-lightbox-title="4. 星躍 · Starlight Vault" data-lightbox-desc="C3 (Gen-1): flat horizontal starlight glyph ring pulsing outward as Monday vaults skyward.">
    <img src="/media/blog/monday-pv-v2/moves/04-xingyue-vault.gif" alt="Monday launching upward off a flat glowing starlight rune circle on wet flagstones" loading="lazy" decoding="async" />
    <figcaption>4. 星躍 · Starlight Vault</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/moves/05-yexuan-cyclone.gif" data-lightbox-title="5. 夜旋 · Midnight Cyclone" data-lightbox-desc="C3 (Gen-1): hollow helical wind ribbons swirling around her body while keeping her face unobstructed.">
    <img src="/media/blog/monday-pv-v2/moves/05-yexuan-cyclone.gif" alt="Monday rising inside swirling silver and rose wind ribbons during Midnight Cyclone" loading="lazy" decoding="async" />
    <figcaption>5. 夜旋 · Midnight Cyclone</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/moves/06-yueshi-cleave.gif" data-lightbox-title="6. 月蝕 · Moonrise Cleave" data-lightbox-desc="C4 (Gen-1): crisp diagonal crimson-white wand cleave with a single twig wand and empty left hand.">
    <img src="/media/blog/monday-pv-v2/moves/06-yueshi-cleave.gif" alt="Monday executing Moonrise Cleave with a bright crimson-white diagonal wand slash" loading="lazy" decoding="async" />
    <figcaption>6. 月蝕 · Moonrise Cleave</figcaption>
  </figure>
</div>

<div class="blog-stage-grid">
  <figure data-lightbox-src="/media/blog/monday-pv-v2/moves/07-luohua-tempest.gif" data-lightbox-title="7. 落華 · Petal Tempest" data-lightbox-desc="C4 (Gen-1): fading cleave bursting into ivory and rose petals sweeping below chin level.">
    <img src="/media/blog/monday-pv-v2/moves/07-luohua-tempest.gif" alt="Monday whipping her wand through a swirling storm of pale ivory and rose petals" loading="lazy" decoding="async" />
    <figcaption>7. 落華 · Petal Tempest</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/moves/08-ninghui-gather.gif" data-lightbox-title="8a. 凝輝 · Daylight Gather" data-lightbox-desc="C5 (Gen-1): quiet stillness portrait as pale-gold dust motes gather onto her twig wand tip.">
    <img src="/media/blog/monday-pv-v2/moves/08-ninghui-gather.gif" alt="Close-up of Monday gathering glowing pale-gold dust motes onto her twig wand tip in cool night mist" loading="lazy" decoding="async" />
    <figcaption>8a. 凝輝 · Daylight Gather</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/moves/09-poxiao-noonbreak.gif" data-lightbox-title="8b. 破曉 · Noonbreak (Dayrise)" data-lightbox-desc="C6 (Gen-1): golden-white dome and Mach ring erupting behind Monday's crisp silhouette and giant Horlicks.">
    <img src="/media/blog/monday-pv-v2/moves/09-poxiao-noonbreak.gif" alt="Massive golden Dayrise dome and horizontal Mach vapor ring expanding behind Monday and Horlicks" loading="lazy" decoding="async" />
    <figcaption>8b. 破曉 · Noonbreak (Dayrise)</figcaption>
  </figure>
</div>

## 4. What Actually Fixed It (and Went Really Well)

Once I stopped trying to force one unbroken distant shot to carry everything, the whole film clicked into place:

<table class="blog-table">
<thead>
<tr><th>Decision</th><th>Earlier Chained Cut (v7.5)</th><th>Final Version 2 (v8.0)</th></tr>
</thead>
<tbody>
<tr><td><strong>Shot structure</strong></td><td>3 chained 8s wide clips (<code>T1 → T2 → T3</code>)</td><td><strong>6 fresh Gen-1 clips</strong> straight from clean <code>2K</code> plates</td></tr>
<tr><td><strong>Head size in frame</strong></td><td>~85 px (tiny during fast spins)</td><td><strong>~125–320 px</strong> medium / low-angle hero cuts</td></tr>
<tr><td><strong>Risky moves</strong></td><td>360° back-spin &amp; frontal upside-down flip</td><td>Safer <strong>180° half-pivot</strong> &amp; moon-backlit side-profile arc</td></tr>
<tr><td><strong>Timing &amp; speed</strong></td><td>Heavy EDL speed-ramping &amp; slow-mo warps</td><td>Strict <strong><code>1.00×</code> native 24 fps</strong> + 23 frames of crisp static pauses</td></tr>
<tr><td><strong>Sharpness across cuts</strong></td><td>Compounded to 2.7× harsh halos by clip 3</td><td>Silky uniform cel ink from opening frame to climax</td></tr>
<tr><td><strong>Costume &amp; companion</strong></td><td>Belted, bone charms, Kopi teleporting at 9s</td><td>Short bob, unbelted plaid shirt-dress, Kopi absent mid-fight</td></tr>
<tr><td><strong>Impact style</strong></td><td>Crimson-bordered B&amp;W flashes &amp; hard mutes</td><td>Subtle warm glow, gentle pause shake, smooth LPF dip + drone</td></tr>
</tbody>
</table>

### The 6 Fresh Gen-1 Clips (and Their Start Plates)

Each clip below was rendered independently at `1920×1080` directly from its own clean `2K` painted keyframe — **zero** daisy-chaining from the previous clip's last frame — and trimmed to pure `1.00×` playback plus one crisp static pause frame.

<table class="blog-table">
<thead>
<tr><th>Clip</th><th>Moves</th><th>Raw → Used (+ Pause)</th><th>Framing</th><th>Why It Stayed Clean</th></tr>
</thead>
<tbody>
<tr><td><strong>C1</strong></td><td><code>月牙</code> + <code>暮旋</code></td><td>4s → 85f + <strong>3f</strong> hold</td><td>50mm knee-up medium</td><td>Solo hero, no Kopi teleport, safer 180° half-pivot keeps face visible</td></tr>
<tr><td><strong>C2</strong></td><td><code>逆月</code></td><td>3s → 61f + <strong>3f</strong> hold</td><td>28mm low side-profile</td><td>Moon-backlit profile arc avoids frontal upside-down anatomy melt</td></tr>
<tr><td><strong>C3</strong></td><td><code>星躍</code> + <code>夜旋</code></td><td>4s → 81f + <strong>3f</strong> hold</td><td>35→50mm ascending</td><td>Flat rune ring + hollow wind helix leaving face unobstructed</td></tr>
<tr><td><strong>C4</strong></td><td><code>月蝕</code> + <code>落華</code></td><td>3s → 61f + <strong>4f</strong> hold</td><td>35mm knee-up apex</td><td>Starts loaded overhead; single wand lock; petals stay below chin</td></tr>
<tr><td><strong>C5</strong></td><td><code>凝輝</code> <em>(Ma)</em></td><td>3s → 68f + <strong>5f</strong> hold</td><td>85mm tight portrait</td><td>Dedicated open-eyed cold-slate stillness beat before detonation</td></tr>
<tr><td><strong>C6</strong></td><td><code>破曉</code> <em>(Dayrise)</em></td><td>3s → 68f + <strong>5f</strong> hold</td><td>24mm wide composite</td><td>Horlicks baked into plate; dome erupts behind Monday's silhouette</td></tr>
</tbody>
</table>

<div class="blog-stage-grid">
  <figure data-lightbox-src="/media/blog/monday-pv-v2/plates/p1-c1-m1m2.webp" data-lightbox-title="Plate P1 → Clip C1 (月牙 + 暮旋)" data-lightbox-desc="50mm knee-up 3/4 medium shot painted with NB3. Solo coiled lunge, single right-hand twig wand, empty left hand, no Kopi or Horlicks behind head.">
    <img src="/media/blog/monday-pv-v2/plates/p1-c1-m1m2.webp" alt="P1 start plate: Monday coiled in a 50mm knee-up medium stance in a misty stone courtyard" loading="lazy" decoding="async" />
    <figcaption>P1 → C1 · 月牙 + 暮旋 (4s)</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/plates/p2-c2-m3.webp" data-lightbox-title="Plate P2 → Clip C2 (逆月)" data-lightbox-desc="28mm low-angle side-profile takeoff coil framing the crimson blood moon and far-right mist-veiled Horlicks.">
    <img src="/media/blog/monday-pv-v2/plates/p2-c2-m3.webp" alt="P2 start plate: Monday crouched in side profile facing a crimson blood moon and distant Horlicks" loading="lazy" decoding="async" />
    <figcaption>P2 → C2 · 逆月 (3s)</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/plates/p3-c3-m4m5.webp" data-lightbox-title="Plate P3 → Clip C3 (星躍 + 夜旋)" data-lightbox-desc="35mm ascending low-3/4 vault over a flat horizontal starlight rune circle with clean sky behind Monday's hat.">
    <img src="/media/blog/monday-pv-v2/plates/p3-c3-m4m5.webp" alt="P3 start plate: Monday leaping off a glowing horizontal starlight rune circle with blood moon upper-left" loading="lazy" decoding="async" />
    <figcaption>P3 → C3 · 星躍 + 夜旋 (4s)</figcaption>
  </figure>
</div>

<div class="blog-stage-grid">
  <figure data-lightbox-src="/media/blog/monday-pv-v2/plates/p4-c4-m6m7.webp" data-lightbox-title="Plate P4 → Clip C4 (月蝕 + 落華)" data-lightbox-desc="35mm knee-up solo hero pose with single right-hand twig wand raised overhead and empty left hand.">
    <img src="/media/blog/monday-pv-v2/plates/p4-c4-m6m7.webp" alt="P4 start plate: solo Monday raising one twig wand overhead in a misty gothic courtyard" loading="lazy" decoding="async" />
    <figcaption>P4 → C4 · 月蝕 + 落華 (3s)</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/plates/p5-c5-m8a.webp" data-lightbox-title="Plate P5 → Clip C5 (凝輝 · Ma)" data-lightbox-desc="85mm open-eyed tight portrait in cool slate night mist with delicate golden motes starting to gather on the wand tip.">
    <img src="/media/blog/monday-pv-v2/plates/p5-c5-m8a.webp" alt="P5 start plate: tight 85mm open-eyed portrait of Monday with golden dust motes near her twig wand" loading="lazy" decoding="async" />
    <figcaption>P5 → C5 · 凝輝 Ma (3s)</figcaption>
  </figure>
  <figure data-lightbox-src="/media/blog/monday-pv-v2/plates/p6-c6-m8b.webp" data-lightbox-title="Plate P6 → Clip C6 (破曉 · Dayrise)" data-lightbox-desc="24mm monumental wide composite locking colossal Horlicks's scale and Monday's blazing pre-detonation wand spark.">
    <img src="/media/blog/monday-pv-v2/plates/p6-c6-m8b.webp" alt="P6 start plate: wide shot of Monday raising a blazing golden wand beside colossal Horlicks behind misty arches" loading="lazy" decoding="async" />
    <figcaption>P6 → C6 · 破曉 Dayrise (3s)</figcaption>
  </figure>
</div>

A few habits saved the most time and money:
- **Designing *for* camera-friendly silhouettes:** simplifying Monday's outfit (short bob, unbelted charcoal plaid shirt-dress, plain crossbody strap, one round brass `M` disc) stopped mid-video character swaps completely.
- **Letting timing live inside the prompt:** asking each standalone clip for exact beats (*coil → snap slash → follow-through*) at fixed **`1.00×` `24 fps`** felt far smoother than warping frame speed afterward. Only intentional **3-to-5-frame pause holds** stayed — and every single freeze frame was inspected at `1:1` first so it never landed on a smear.
- **Running cheap `360p` risk proofs first:** testing just the two riskiest shots (the `180°` pivot and the moon-profile kick) at `360p` caught a headroom tweak before rendering all six `1080p` clips in under three minutes.
- **Smooth sound design over dead air:** replacing hard digital-zero silence with a two-stage low-pass filter dip and rising sub-bass drone kept tension alive right into the golden *Dayrise* boom.

<figure class="story-plate story-plate--wide" data-lightbox-src="/media/blog/monday-pv-v2/v8-consistency-3x3.webp" data-lightbox-title="Version 2 Character Consistency (3×3 Check)" data-lightbox-desc="Nine crops from the finished v8.0 1080p master (5.9s through 24.6s): identical short bob, unbelted plaid shirt-dress, brass M disc, glasses, and clean ink weight across standalone Gen-1 shots.">
  <img src="/media/blog/monday-pv-v2/v8-consistency-3x3.webp" alt="3x3 grid of Monday close-ups across the entire finished v8.0 film showing consistent short bob hair, round glasses, brass M witch hat, and unbelted charcoal plaid shirt-dress" loading="lazy" decoding="async" />
  <figcaption>Nine frames pulled straight from the finished Version 2 master (5.9s to 24.6s) — consistent face, hair, strap, glasses, and soft ink across every independent shot.</figcaption>
</figure>

<figure class="story-plate story-plate--wide" data-lightbox-src="/media/blog/monday-pv-v2/v8-proof-4x3.webp" data-lightbox-title="Version 2 Full Timeline Proof (12 Beats)" data-lightbox-desc="All twelve story beats from S01c reveal through the full eight-move showcase, golden Dayrise dome, dawn close-up, and Kopi's reunion blink.">
  <img src="/media/blog/monday-pv-v2/v8-proof-4x3.webp" alt="4x3 contact sheet covering all twelve beats of Monday's finished Version 2 character intro PV" loading="lazy" decoding="async" />
  <figcaption>All twelve beats of the finished Version 2 cut — from the Kopi-exit reveal through all eight moves, the golden Dayrise dome, dawn close-up, and Kopi's quiet return.</figcaption>
</figure>

## 5. Five Takeaways for the Next Short

1. **Never chain AI video generations (`clip N → clip N+1`)** — start every shot fresh from its own clean `2K` keyframe plate.
2. **Frame closer when bodies move fast** — more pixels on the face means cleaner animation; save wide angles for reveals and dramatic silhouettes.
3. **Choreograph for readability** — 180° pivots, side-profile aerials, clean sky behind the head, and simpler costumes beat cramming every detail into one shot.
4. **Test the two riskiest shots cheap at `360p`, zoom to `1:1`, then render `1080p`.**
5. **Finish like a real film:** crisp static pauses beat heavy speed-ramps, smooth audio dips beat hard mutes, and a 5-second dark outro keeps YouTube's End Screen completely off your credits.

## 6. Watch &amp; Explore

<a class="blog-cta" href="/films/?film=monday-yaoyi-daylight-saintess-pv">
<img src="/media/films/monday-yaoyi-daylight-saintess-pv-poster.webp" alt="曜一 · 白晝聖女 — Character Intro PV v2 poster" loading="lazy" decoding="async" />
<span>
<span class="blog-cta__eyebrow">Short Film · Version 2 (Dual Track)</span>
<span class="blog-cta__title">曜一 · 白晝聖女 — 角色介紹 PV (0:53)</span>
<span class="blog-cta__desc">Full 1080p showcase with Mandarin &amp; English audio tracks, matching captions, and all eight moves.</span>
</span>
<span class="btn btn-primary btn-sm">Open Short Film →</span>
</a>

<a class="blog-cta" href="/films/monday-yaoyi-daylight-saintess-pv/script/">
<img src="/media/blog/monday-pv-v2/resources/all-6-plates-3x2.webp" alt="All six Gen-1 2K start plates P1 through P6 used for Omni 1.2 Flash" loading="lazy" decoding="async" />
<span>
<span class="blog-cta__eyebrow">Technical Resources · v8.0</span>
<span class="blog-cta__title">Prompts, Actual Inputs &amp; Artifacts</span>
<span class="blog-cta__desc">Per-move sheet separating the 6 single-input 2K plates fed to Omni from upstream canon refs and design-only 3D studies, plus verbatim prompts, QA sheets, and interaction IDs.</span>
</span>
<span class="btn btn-primary btn-sm">Open Resources →</span>
</a>

You can also read **[Part 1: How I Built a 30-Second Anime Fight Scene for Under $5 →](/blog/how-i-built-a-30-second-anime-fight-scene-for-under-5/)**, inspect the pipeline notes in the **[Motion Lab section of 3D Lab](/lab/#motion-pv-lab)**, or visit **[Monday's Character Profile](/characters/monday/)**.

~ eterna2
