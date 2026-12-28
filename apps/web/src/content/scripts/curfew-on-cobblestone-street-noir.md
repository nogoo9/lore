---
title: "Curfew on Cobblestone Street v2 — Production Script"
subtitle: "Final v6 shooting script, prompts, sound mix, SRT captions, and production logbook (53.87s, 1080p)"
filmSlug: "curfew-on-cobblestone-street-noir"
duration: "0:54"
youtubeUrl: "https://youtu.be/CT_lCtfAr3g"
date: "Dec 28, 2026"
summary: "Cleaned archival production record for Curfew on Cobblestone Street v2 (v6 final cut): locked specs, scene-by-scene I2V prompts, transition design, voice casting, pronunciation tests, take log, and lessons learned."
---

Archival production record for **Curfew on Cobblestone Street v2** (`v6` final cut, published on YouTube at [youtu.be/CT_lCtfAr3g](https://youtu.be/CT_lCtfAr3g) and on Lore at [Short Films](/films/?film=curfew-on-cobblestone-street-noir)). Earlier `v2` through `v5` cuts (along with how they relate to the original `0:21` `v1` film) are summarized in the Revision History at the end so the top half reflects only the locked final film.

## 1. Locked Release Specs (`v6`)

| Item | Final Value |
| :--- | :--- |
| **Title** | Curfew on Cobblestone Street v2 *(Clean Bounty / Sly Rogue cut)* |
| **Runtime** | `53.87s` container / audio (`53.83s` video stream, `1,292` frames at `24 fps CFR`) |
| **Format** | `1920×1080` (`16:9`), H.264 High@L4.1, `yuv420p`, `bt709` (`tv` range), `+faststart` |
| **YouTube Master** | `CRF 14`, `-preset slow -aq-mode 3`, AAC `48 kHz` stereo `256 kbps` (`172.00 MiB` / `180,354,192 B`) |
| **Web Encode** | `CRF 18`, `-maxrate 10M -bufsize 20M`, AAC `192 kbps` (`61.80 MiB` / `64,798,808 B`) |
| **Loudness (`ebur128`)** | `-14.6 LUFS` integrated, `-1.4 dBTP` true peak, `5.4 LU` LRA *(2-pass `loudnorm` target: `-14 LUFS`, `-1.5 dBTP`; `+0.1 dB` post-encode AAC overshoot)* |
| **Captions** | `17`-cue English `.srt` (`1,087 B`), zero overlap, published on YouTube |
| **Video Model** | `gemini-omni-1.2-flash` (`1080p`, `16:9`, integer `duration` seconds) |
| **Voiceover Model** | `gemini-3.8-flash-tts` (`24 kHz` source resampled to `48 kHz` stereo) |
| **Score Model** | `lyria-4` (`48 kHz` stereo WAV: dark drone bed + solo muted trumpet) |
| **Impact Frames** | `gemini-nano-banana-3` (`16:9`, `2K` ink-and-parchment chiaroscuro stills) |
| **Post / Assembly** | Python, Pillow (`3840×2160→1080p` serif overlays & edits), NumPy (ROI bloom, watch ticks, de-esser, Foley), `ffmpeg` |
| **Total Assets Rendered** | `14` I2V video clips (`9` used in `v6`, `5` superseded), `3` impact frames, `2` music beds, `40` WAV audition/VO/SFX files across all iterations |
| **Release Links** | YouTube: [youtu.be/CT_lCtfAr3g](https://youtu.be/CT_lCtfAr3g) · Film: [Short Films](/films/?film=curfew-on-cobblestone-street-noir) · Stills: [Film Stills](/gallery/film-stills/) · Story: [Curfew on Cobblestone Street](/fiction/curfew-on-cobblestone-street/) |

**Logline:** On a curfewed night, the Royal Treasury Ledger goes missing. A night-blind witch-detective and her giant stitched cat borrow a cemetery streetlamp, track a pack of trench-coated wererats by a ticking pocket watch, clear the ambush offscreen, recover the Ledger (pocketing a small brass armillary as her fee), and walk home while the figure from the window keeps watch.

## 2. Character & Continuity Locks

<figure class="story-plate story-plate--wide" data-lightbox-src="/media/characters/concept/monday-turnaround-v4-2k.webp" data-lightbox-title="Monday, Kopi &amp; Horlicks Turnaround" data-lightbox-desc="Charcoal plaid identity reference sheet used across the short film.">
  <img src="/media/characters/concept/monday-turnaround-v4-2k.webp" alt="Turnaround sheet showing Monday in charcoal plaid, tuxedo kitten Kopi, and ginger tabby doll Horlicks" loading="lazy" decoding="async" />
  <figcaption>Identity lock: Monday, Kopi, and Horlicks (<a href="/characters/monday/">full dossier</a>)</figcaption>
</figure>

<figure class="story-plate story-plate--wide" data-lightbox-src="/media/characters/concept/giant-horlicks-turnaround-2k.webp" data-lightbox-title="Giant Horlicks Turnaround" data-lightbox-desc="Standing 3.2-meter form holding the detached brass gas lantern, with locked button-eye chirality and sewn-shut mouth.">
  <img src="/media/characters/concept/giant-horlicks-turnaround-2k.webp" alt="Standing turnaround sheet for giant Horlicks in a patched green sweater holding a brass gas lantern" loading="lazy" decoding="async" />
  <figcaption>Giant Mode reference: 3.2 m upright Horlicks (<a href="/characters/monday/#production-resources">voice &amp; continuity notes</a>)</figcaption>
</figure>

- **Monday:** Round wire-rimmed glasses, dark bob, charcoal plaid shirt-dress, oversized witch hat with brass `M` badge and hanging charms, crossbody bag stamped `KIBBLES FOR KOPI`, twig wand. Deadpan throughout. Severe night blindness explains why Horlicks carries the streetlamp.
- **Horlicks (Giant Mode, `3.2 m` upright canon lore):** Stitched ginger tabby in a patched olive-green knit sweater. *(Note: `3.2 m` remains canon lore for future shorts; tight alley/attic framing reads slightly closer in perspective while staying consistent shot to shot.)* **Anatomical right eye (viewer's left): amber X-button. Anatomical left eye (viewer's right): violet X-button. Notched right ear (viewer's left). Mouth rigidly sewn shut with taut stitches and zero lip movement.** Never mirror `S2` or `S4a` horizontally, or these asymmetric markers flip.
- **Kopi:** Exactly **one** stitched tuxedo kitten perched on Monday's hat brim.
- **Syndicate Enforcers (Wererats):** Hunched rat-folk in dark charcoal trench coats, bare tails, claws, pale cracked bone half-masks, curved blades.

## 3. Voice Casting & Pronunciation (`gemini-3.8-flash-tts`)

- **Locked voice (Monday):** `voice_4bwzuwi3repd` (custom prompted voice; dry mid-20s delivery with a wry noir edge). Direct `replicated` cloning requires a separate `consent_audio` recording, so prompted voices were used instead.
- **Kopi kitten SFX:** `Aoede` (brief `"Mew."`, high-passed at `350 Hz`, capped at `0.45s`, placed at `42.45s`, `-7.5 dB`).
- **Low groan (Impact Montage):** `Algenib` (`<groan>`, pitch-shifted `-3` semitones, band-passed `80–740 Hz`, blended through alley reverb at `28.85s`).
- **Split-line rule:** Generate lines crossing a cut (`S4a → S4b`) as one continuous TTS take using `<short pause>` (keep `...` ellipses for SRT/display only; strip them from TTS input), then slice at the pause midpoint so pitch does not reset.
- **Per-beat direction:** Pass short `--style` cues per scene rather than one flat style across the script.

### Audition Comparison

| Voice ID | Type / Pitch | Feel & Transcript QA | Selected |
| :--- | :--- | :--- | :---: |
| `voice_4bwzuwi3repd` | Prompted / mid-20s | Dry, wry edge matching target cadence; clean reads with phonetic spelling | **Locked** |
| `voice_z6azzb490b5g` | Prompted / early-20s | Flat monotone, clipped consonants; dropped final `s` on unhyphenated `Horlicks` until spelled `Hor-licks` | Alternate |
| `voice_ncgeikyeugi1` | Prompted / early-20s | Low dry contralto, articulated deadpan pacing; clean `Horlicks` read | Alternate |
| `en-us-assistant-1` | Prebuilt / low, 29 | Best non-custom dry deadpan fit with natural pauses | Fallback |
| `en-us-tova` | Prebuilt / low, 36 | Breathier read; slightly slurred `"forgets"` | No |
| `en-us-techagent-6` | Prebuilt / low, 35 | Slow, deep; read `"Horlicks"` as `"Horrocks"` | No |
| `Kore` | Prebuilt / medium | Brisk, crisp; misread `"Wererats"` | No |
| `en-us-training-7` | Prebuilt / low, 29 | Fast, youthful; nailed `"Wererats"` but read `"Horrocks"` | No |

### Pronunciation Findings & ASR Caveat

| Name | Recommended Spelling | Observed Test Result |
| :--- | :--- | :--- |
| **Horlicks** | `Hor-licks` *(or `Hor licks`)* | `Hor-licks` and `Hor licks` transcribed cleanly. In `v5`, `vo_s1b.wav` and `vo_s4_full.wav` used plain `Horlicks`: `vo_s1b` ASR drifted to `"Horrocks"` (verified clean by ear), while `vo_s4_full` passed. Use `Hor-licks` on future runs for safer reads, and avoid `Hawr-licks` (misread as `"How are licks"`). |
| **Kopi** | `Koh-pee` | Used in `v4` and `v5` `vo_s6.wav` to avoid the `"copy's bag"` sound heard in an earlier `v3` draft; automated ASR still wrote `"copy"`, so always confirm by ear rather than relying on transcription alone. |

*(Automated transcription also misheard `"Royal"` as `"Broil"` in `vo_s1a` and `"Book"` as `"Fog"` in `vo_s7`. Every `v5` stem was checked by ear before export.)*

## 4. Final `v5` Timeline & Cut Architecture

All shots are trimmed frame-accurately at `24 fps CFR` (`-frames:v`, never `-c copy`) and normalized to `1920×1080`, `yuv420p`, `bt709/tv`, `48 kHz` stereo before assembly. Hard cuts carry noir pacing across Act I and Act II; `xfade` dissolves are reserved for title entry and time/location shifts.

| Timecode | Length | Shot / Take | VO / SFX Beat | Transition / Post Treatment |
| :--- | ---: | :--- | :--- | :--- |
| `0:00.00–0:02.83` | `2.83s` (`68f`) | **Title Card** | Curfew bell (`0.12s`) + muted-horn tease (`0.0–3.1s`) | Supersampled `3840→1080p` Georgia serif over slate fog + match/spark sweep; `0.4s` fade into `S1` starting at `0:02.43` |
| `0:02.43–0:08.93` | `6.50s` (`156f`) | **S1** (`S1_take01.mp4`) | `"Royal Ledger is gone."` *[lamp snap `4.58s`]* `"I'm night-blind. Horlicks borrowed a streetlamp."` | Hard cut to `S2`; native `S1` iron snap/footsteps + cast-iron accent (`4.58s`); `S2` rain J-cut enters `0.30s` early |
| `0:08.93–0:14.93` | `6.00s` (`144f`) | **S2** (`S2_take01.mp4`) | `"Curfew keeps everyone inside. Plenty of eyes. Nobody talks."` | Hard cut to `S3a`; held full `144f` so upper-right shutter eyes blink and pull back |
| `0:14.93–0:17.68` | `2.75s` (`66f`) | **S3a** (`S3a_take01.mp4`) | `"Pocket watch. Still ticking."` *(tick SFX `14.95–20.00s`)* | Scale-break match cut to `S3b`; static tail trimmed |
| `0:17.68–0:21.52` | `3.83s` (`92f`) | **S3b** (`S3b_take02.mp4`) | `"Treasury crest. They're close."` *(dead stop at `20.00s`)* | `1.97s` VO-free dread (`19.78–21.75s`): bed fades out, watch ticks stop dead on boot, native splash + `shing` J-cut (`21.16s`) |
| `0:21.52–0:25.77` | `4.25s` (`102f`) | **S4a** (`S4a_take01.mp4`) | `"Too close. Lucky for me, Horlicks forgets..."` | `2.6°→0°` Dutch tilt settle + `1.05→1.13×` push-in (trimmed before late left-edge morphs); hard snap cut to `S4b` |
| `0:25.77–0:27.77` | `2.00s` (`48f`) | **S4b** (`S4b_take01.mp4`) | `"...he's stuffed."` | Music drops dead; rain ducked `-15.5 dB`; ROI-masked lantern bloom centered at `(440, 810)` with hard cutoff at `x=840` (zero muzzle spill) |
| `0:27.77–0:29.43` | `1.67s` (`40f`) | **Impact Montage** | Whoosh, plush whump, bronze bell clang, coat/bone clack, wet slam, dagger pings, low groan, latch | `2f` amber flash → `6f IF1` → `2f` ink → `6f IF2` → `2f` ink → `8f IF3` → `3f` fade → `11f` (`0.46s`) dark breath |
| `0:29.43–0:36.68` | `7.25s` (`174f`) | **S5** (`S5_take05.mp4`) | `"Found the Ledger, and the stolen gold. That shadow outside stepped back."` | Fast `12f` (`0.50s`) lantern-first radial reveal at `(935, 315)`; trimmed `0.55s–7.80s`; gentle centered `1.0→1.03×` push (keeps window exit and open ledger uncropped); horn echo motif (`-19.5 dB`); `0.6s` fade to `S6` |
| `0:36.08–0:43.33` | `7.25s` (`174f`) | **S6** (`S6_take01.mp4`) | `"Book's safe. Brass one's my fee. First ferry's at seven, Kopi."` *[mew `42.45s`]* | De-essed `5.5–8.5 kHz` (`-3.8 dB`); trimmed early so Horlicks's ears stay unclipped; `0.8s` fade to `S7` |
| `0:42.53–0:53.87` | `11.33s` (`192f` + `80f`) | **S7 + Credits** *(credits `0:50.53–0:53.87`)* | `"Book goes back. Shadow's out there."` *[eyes `46.85s`]* `"Still owe the city a lamp."` | Global `-65%` slate desaturation + warm lantern lift; tracked blinking eyes inside upper-right archway pane (`1308→1342, 320→258`, half-spacing `dx_eye=4.6 px`, `9.2 px` apart); solo trumpet carries to silence |

## 5. Scene-by-Scene Script, Stills & I2V Prompts

*(Note for prompt reuse: archival prompts below are preserved verbatim from the run. If reusing `S2`–`S6` directly, keep Monday's `KIBBLES FOR KOPI` bag stamp intact alongside `"no added text"`, add `notched right ear (viewer's left)` and explicit paw sides where omitted, and note that in `S7`'s rear view Horlicks's notched right ear flips to **viewer's right**.)*

### Title Card (`0:00.00–0:02.83`, `0.4s` fade into `S1` at `0:02.43`)
Slate watercolor fog with a golden match/spark sweep over Georgia serif text (`#F2ECDE`, subtitle `#ECD29E`):
> **CURFEW ON COBBLESTONE STREET**  
> *A NOIR SHORT BY ETERNA2*

### S1 — Cemetery Gate (`0:02.43–0:08.93`, `S1_take01.mp4`)
<figure class="story-plate story-plate--wide" data-lightbox-src="/media/characters/concept/monday-wallpaper-late-for-curfew-2k.webp" data-lightbox-title="Scene 1 · Cemetery Gate">
  <img src="/media/characters/concept/monday-wallpaper-late-for-curfew-2k.webp" alt="Monday exiting the cemetery gate beneath a curfew sign as giant Horlicks lifts a glowing gas lantern" loading="lazy" decoding="async" />
</figure>

- **VO (`vo_s1a.wav`, `dry, matter-of-fact`):** `"Royal Ledger is gone."`
- *[Cast-iron snap & sparks at `0:04.58`]*
- **VO (`vo_s1b.wav`, `dry, deadpan, slightly weary`; TTS input: plain `Horlicks`, ear-verified):** `"I'm night-blind. Horlicks borrowed a streetlamp."`
- **I2V prompt (`1080p`, `7s`):**
  > Single continuous unbroken shot, no scene cuts. Slow push-in from locked eye-level. Monday walks calmly forward past the open iron gate without looking back; exactly one tiny tuxedo kitten Kopi stays still on her hat brim. Keep Monday's round glasses, charcoal plaid shirt-dress, and brass M badge intact. Behind her, giant stitched orange cat Horlicks (anatomical right eye on viewer's left is amber X-button, anatomical left eye on viewer's right is violet X-button, notched right ear on viewer's left, mouth rigidly sewn shut, taut stitches, zero lip movement) makes ONE decisive downward yank with his right paw, tearing the single lit brass gas lantern cleanly off the iron pillar hook in one brief spray of brass sparks. Exactly one lantern exists; the bare iron scroll hook stays empty behind him. Horlicks lowers the freed swinging lantern slightly by its wire ring and takes one heavy step forward into drifting fog. Deadpan timing, watercolor-and-ink texture, no double-pull. No dialogue, no captions, no added text.

### S2 — Watchers in the Brick (`0:08.93–0:14.93`, `S2_take01.mp4`)
<figure class="story-plate story-plate--wide" data-lightbox-src="/media/gallery/curfew-v2/02-watchers-in-the-brick.webp" data-lightbox-title="Scene 2 · Watchers in the Brick">
  <img src="/media/gallery/curfew-v2/02-watchers-in-the-brick.webp" alt="Giant Horlicks and Monday walking down a wet brick alley while amber eyes watch from a shuttered window" loading="lazy" decoding="async" />
</figure>

- **VO (`vo_s2.wav`, `quiet, observant, measured`):** `"Curfew keeps everyone inside. Plenty of eyes. Nobody talks."`
- **I2V prompt (`1080p`, `6s`):**
  > Single continuous unbroken shot, no scene cuts. Slow backward tracking shot slightly below eye-level down the wet brick alley. Giant stitched cat Horlicks (anatomical right eye on viewer's left amber X-button, anatomical left eye on viewer's right violet X-button, mouth rigidly sewn shut, taut stitches, zero lip movement) walks steadily toward camera with a one-paw grip on the detached glowing brass lantern, sweeping warm amber light downward across the wet cobblestones and puddles. Monday walks deadpan beside him with exactly one Kopi perched still on her hat brim, wand held low. Falling rain streaks through gaslight; mist drifts past alley drains. Both pairs of amber eyes inside the upper-right shutter slit blink once and recoil slightly back into shadow. Painterly watercolor-and-ink motion, no extra characters, no lantern trail. No dialogue, no captions, no added text.

### S3a — The Clue in the Mud (`0:14.93–0:17.68`, `S3a_take01.mp4`)
<figure class="story-plate story-plate--wide" data-lightbox-src="/media/fiction/curfew-on-cobblestone-street/02-pocket-watch.webp" data-lightbox-title="Scene 3a · The Clue in the Mud">
  <img src="/media/fiction/curfew-on-cobblestone-street/02-pocket-watch.webp" alt="Monday crouching over an open glowing brass pocket watch on rain-slicked cobblestones" loading="lazy" decoding="async" />
</figure>

- **VO (`vo_s3a.wav`, `low, hushed, intent`):** `"Pocket watch. Still ticking."`
- **I2V prompt (`1080p`, `4s`, trimmed `66f`):**
  > Single continuous unbroken shot, no scene cuts. Subtle push-in toward Monday crouching over the glowing antique brass pocket watch on wet cobblestones (watch chain extending right). Monday holds her twig wand steady above the watch as soft golden sparks drift down; deadpan expression behind round glasses, single Kopi alert on her hat brim. Giant cat Horlicks stands upright on the right holding the single gas lantern steady overhead (anatomical right eye viewer's left amber, anatomical left eye viewer's right violet, mouth rigidly sewn shut, taut stitches, zero lip movement). Soft rain falls with gentle puddle ripples. No dialogue, no captions, no added text.

### S3b — Pocket Watch Insert (`0:17.68–0:21.52`, `S3b_take02.mp4`)
<figure class="story-plate story-plate--wide" data-lightbox-src="/media/gallery/curfew-v2/03b-watch-insert.webp" data-lightbox-title="Scene 3b · Pocket Watch Insert">
  <img src="/media/gallery/curfew-v2/03b-watch-insert.webp" alt="Extreme close-up of a cracked brass pocket watch dial showing balance scales in a rain-rippled puddle" loading="lazy" decoding="async" />
</figure>

- **VO (`vo_s3b.wav`, `low, taut, clear consonants`):** `"Treasury crest. They're close."`
- **I2V prompt (`1080p`, `4s`, trimmed `92f`):**
  > Single continuous unbroken shot, no scene cuts. Locked extreme close-up macro shot of the open antique brass pocket watch resting in wet cobblestone puddle ripples, brass chain exiting frame-right, twig wand tip with one small golden spark at upper-left. Keep only the tiny etched balance-scales crest on the cracked glowing dial — zero letters, zero words, zero numerals, zero brands. The slender dark second hand ticks twice decisively while fine misty vapor drifts faintly off the brass rim and rain ripples widen across the puddle. Starting around the halfway mark, heavy unseen boots shake concentric impact ripples from the right edge of the puddle as a looming dark trench-coated wererat silhouette holding a gleaming curved steel dagger slides silently over the wet puddle reflection toward the watch, casting a cold shadow right across the brass dial and dimming the golden glow by the final frame. Tense noir buildup, painterly watercolor-and-ink motion, zero gore, no hands grabbing the watch, no scene cut. No dialogue, no captions, no added text.

### S4a — Alley Ambush (`0:21.52–0:25.77`, `S4a_take01.mp4`)
<figure class="story-plate story-plate--wide" data-lightbox-src="/media/gallery/curfew-v2/04-alley-ambush.webp" data-lightbox-title="Scene 4a · Alley Ambush">
  <img src="/media/gallery/curfew-v2/04-alley-ambush.webp" alt="Four trench-coated wererats in bone half-masks closing in on Monday and giant Horlicks in pouring rain" loading="lazy" decoding="async" />
</figure>

- **VO (`vo_s4_full.wav` part 1, `low, taut, wry turn`):** `"Too close. Lucky for me, Horlicks forgets..."`
- **Post camera:** `2.6°→0°` Dutch tilt settle + `1.05→1.13×` push-in (trimmed `102f`).
- **I2V prompt (`1080p`, `6s`, trimmed `102f`):**
  > Single continuous unbroken shot, no scene cuts. Start framed near Horlicks's glowing brass lantern and Monday's glasses, then execute a smooth brisk pull-back reveal into the full rainy brick alley composition. Keep the four foreground and two shadow trench-coated wererats in pale cracked bone half-masks tense and grounded with subtle rain-soaked breathing sway only — no charging, no fighting, exact count 4 foreground + 2 background shadows. Monday plants her boots deadpan raising her sparking twig wand slightly; single Kopi fixed on her hat brim. Giant stitched cat Horlicks (anatomical right eye viewer's left amber, anatomical left eye viewer's right violet, mouth rigidly sewn shut, taut stitches, zero lip movement) plants hind paws in puddles holding the single lantern on his right paw. Heavy rain, steady exposure, no gore. No dialogue, no captions, no added text.

### S4b — Horlicks Button Eyes Insert (`0:25.77–0:27.77`, `S4b_take01.mp4`)
<figure class="story-plate story-plate--wide" data-lightbox-src="/media/gallery/curfew-v2/04b-horlicks-eyes-insert.webp" data-lightbox-title="Scene 4b · Button Eyes Close-Up">
  <img src="/media/gallery/curfew-v2/04b-horlicks-eyes-insert.webp" alt="Close-up of giant Horlicks in pouring rain holding up a brass lantern with amber right and violet left button eyes" loading="lazy" decoding="async" />
</figure>

- **VO (`vo_s4_full.wav` part 2, sliced after `<short pause>`):** `"...he's stuffed."`
- **I2V prompt (`1080p`, `3s`, trimmed `48f`):**
  > Single continuous unbroken shot, no scene cuts. Locked dramatic low-angle close-up in pouring rain. Giant stitched cat Horlicks looms motionless with his anatomical right eye (viewer's left) amber X-button, anatomical left eye (viewer's right) violet X-button, notched right ear on viewer's left, and mouth rigidly sewn shut, taut stitches, zero lip movement — no blinking, no stitch rippling. His massive stitched right paw (lower-left foreground) pushes the single lit brass gas lantern slightly closer toward the camera lens. Rain streaks shimmer in golden backlight; water drips off the brass cap. Keep exposure steady for post-composite flare. No dialogue, no captions, no added text.

### Impact Montage (`0:27.77–0:29.43`, `40f`)
<div class="blog-stage-grid">
  <figure data-lightbox-src="/media/gallery/curfew-v2/if1-lantern-paw-sweep.webp" data-lightbox-title="IF1 · Lantern Paw Sweep">
    <img src="/media/gallery/curfew-v2/if1-lantern-paw-sweep.webp" alt="High-contrast ink frame of Horlicks's paw swinging the gas lantern" loading="lazy" decoding="async" />
    <figcaption>IF1 (6f): Lantern paw sweep</figcaption>
  </figure>
  <figure data-lightbox-src="/media/gallery/curfew-v2/if2-wererat-tumble.webp" data-lightbox-title="IF2 · Wererat Tumble">
    <img src="/media/gallery/curfew-v2/if2-wererat-tumble.webp" alt="Inverted parchment ink frame of a tumbling wererat and spinning bone mask" loading="lazy" decoding="async" />
    <figcaption>IF2 (6f): Wererat tumble</figcaption>
  </figure>
  <figure data-lightbox-src="/media/gallery/curfew-v2/if3-puddle-shockwave.webp" data-lightbox-title="IF3 · Puddle Shockwave">
    <img src="/media/gallery/curfew-v2/if3-puddle-shockwave.webp" alt="Black-ink impact frame of Horlicks's paw slamming cobblestones between upturned boots" loading="lazy" decoding="async" />
    <figcaption>IF3 (8f): Puddle shockwave</figcaption>
  </figure>
</div>

Generated in `gemini-nano-banana-3` (`16:9`, `2K`, palette `#0E0F13` + `#EFE5CE` + `#F2A93B`, zero text, zero gore). Sequence: `2f` amber flash → `6f IF1` → `2f` ink → `6f IF2` → `2f` ink → `8f IF3` → `3f` fade → `11f` dark breath.

### S5 — Back-Room Den (`0:29.43–0:36.68`, `S5_take05.mp4` from `S5` keyframe `v11`)
<figure class="story-plate story-plate--wide" data-lightbox-src="/media/gallery/curfew-v2/05-back-room-den-v11.webp" data-lightbox-title="Scene 5 · Back-Room Den">
  <img src="/media/gallery/curfew-v2/05-back-room-den-v11.webp" alt="Attic den with Monday aiming her wand at a window silhouette, two unconscious wererats, grounded steel crowbar, gold SPECIE crate with matte brass armillary, and unlocked Royal Treasury Ledger trailing violet-magenta smoke" loading="lazy" decoding="async" />
</figure>

- **VO (`vo_s5.wav`, `quiet, relieved, then guarded`):** `"Found the Ledger, and the stolen gold. That shadow outside stepped back."`
- **I2V prompt (`1080p`, `8s`, trimmed `0.55s–7.80s` / `174f`):**
  > Single continuous unbroken shot, no scene cuts. Static camera with very gentle slow micro-push toward Monday and the rain-streaked attic window through drifting dust motes. Keep Monday deadpan and tall with intact round glasses, upright brass M badge, and exactly one Kopi perched still on her hat brim, aiming her sparking twig wand steadily leftward toward the window silhouette. Giant stitched orange cat Horlicks stands upright on the right holding the single gas lantern steady overhead — anatomical right eye (viewer's left) is amber X-button, anatomical left eye (viewer's right) is violet X-button, notched right ear on viewer's left, mouth rigidly sewn shut with taut stitches and zero lip movement. Both unconscious adult-sized trench-coated, bone-masked wererats stay completely motionless on the floorboards except one subtle tail-tip flick early in the shot. In the open wooden crate on the left, the matte tarnished antique-brass pedestal armillary relic rests motionless among coins with zero magical glow; keep crate stencils 'CARGO / ROYAL TREASURY / CONFISCATED' and 'FRAGILE - HANDLE WITH CARE / LOT #492-B / CONTENTS: SPECIE' and the single dark blue-grey forged steel crowbar hooked solidly over the crate rim crisp and completely stationary. On the right wooden desk, keep the exact embossed gold lettering 'ROYAL TREASURY LEDGER' sharp on the unlocked cover at the start, no padlock, no clasp, no iron chain anywhere. As delicate ghostly violet-magenta voodoo smoke wisps and faint pale-violet sparks swirl gently up from between the cream pages, the heavy unlocked leather front cover of the ROYAL TREASURY LEDGER slowly lifts and flips gently open leftward on its own (no hands touching it) to reveal yellowed handwritten parchment pages softly lit by fading violet wisps, with one or two inner pages fluttering lightly once before settling open. Near the final two seconds, the tall dark silhouette outside the rain-streaked attic window backs calmly away into the rainy night. Painterly watercolor-and-ink noir style, steady exposure, no extra attackers, no wand firing, no dialogue, no captions, no added text.

### S6 — Dawn Docks (`0:36.08–0:43.33`, `S6_take01.mp4`)
<figure class="story-plate story-plate--wide" data-lightbox-src="/media/fiction/curfew-on-cobblestone-street/05-harbor-dawn.webp" data-lightbox-title="Scene 6 · Dawn Docks">
  <img src="/media/fiction/curfew-on-cobblestone-street/05-harbor-dawn.webp" alt="Monday inspecting a brass armillary sphere at dawn beside Kopi and Horlicks resting a paw over the ground lantern" loading="lazy" decoding="async" />
</figure>

- **VO (`vo_s6.wav`, `warm, dry, understated`; TTS: `Koh-pee`):** `"Book's safe. Brass one's my fee. First ferry's at seven, Kopi."`
- **SFX:** `sfx_kitten_mew.wav` (`Aoede`, `350 Hz` high-pass, `0.45s`, `0:42.45`).
- **I2V prompt (`1080p`, `8s`, trimmed `174f`):**
  > Single continuous unbroken shot, no scene cuts. Very slow calm push-in toward Monday seated on the wet granite harbor quay and the single resting brass lantern beside Horlicks. Golden dawn light brightens gently behind misty spires; moored boats sway subtly on rippling water; fine mist drifts across the harbor. Monday turns the small brass armillary sphere relic gently in both hands, blinking slowly behind round glasses with a tired deadpan expression; single Kopi sits peacefully on her hat brim. Giant stitched cat Horlicks rests his heavy paw steadily on the single ground lantern's handle (anatomical right eye viewer's left amber, anatomical left eye viewer's right violet, mouth rigidly sewn shut, taut stitches, zero lip movement). No second lantern, no morphing relic, no dialogue, no captions, no added text.

### S7 — Archway Outro & Credits (`0:42.53–0:53.87`, credits `0:50.53–0:53.87`, `S7_take01.mp4`)
<figure class="story-plate story-plate--wide" data-lightbox-src="/media/gallery/curfew-v2/07-archway-outro.webp" data-lightbox-title="Scene 7 · Archway Outro (full wide frame)">
  <img src="/media/gallery/curfew-v2/07-archway-outro.webp" alt="Monochrome ink-wash rear view of Horlicks and Monday walking away beneath a stone archway" loading="lazy" decoding="async" />
</figure>

*(Filmed from a pre-cropped `1920×1080` knees-up anchor so frame 1 matches without a jump cut.)*

- **VO (`vo_s7.wav`, `quiet, reflective, dry, flat ending`):** `"Book goes back. Shadow's out there."` *[eyes open at `46.85s`]* `"Still owe the city a lamp."`
- **Credits (`3840×2160→1080p` Pillow, over rain & film grain):** `PRODUCED BY` / `ETERNA2` / `lore.nogoo9.xyz`
- **I2V prompt (`1080p`, `8s`):**
  > Single continuous unbroken shot, no scene cuts. Starting exactly from this knees-up rear archway frame, steady camera follows smoothly from behind as Monday (oversized pointed witch hat with hanging charms, single Kopi silhouette perched on hat brim, plaid dress, leather crossbody bag, twig wand) and towering upright Giant Horlicks (patched knit sweater, ringed striped tail swaying calmly) walk forward away beneath the massive gothic stone archway without turning around, visibly growing smaller into the misty alley depth across the full shot. The single detached brass gas lantern held low in Horlicks's right paw (center-left between them) casts one warm amber pool flickering softly across wet cobblestones. Hold calm atmospheric mist in the upper archway. No duplicate lantern, no duplicate Kopi, no face-turn. No dialogue, no captions, no added text.

## 6. Published English Subtitles (`.srt`, `17` Cues)

```srt
1
00:00:02,550 --> 00:00:04,320
Royal Ledger is gone.

2
00:00:05,100 --> 00:00:06,180
I'm night-blind.

3
00:00:06,460 --> 00:00:08,730
Horlicks borrowed a streetlamp.

4
00:00:09,250 --> 00:00:10,910
Curfew keeps everyone inside.

5
00:00:11,310 --> 00:00:13,580
Plenty of eyes. Nobody talks.

6
00:00:15,100 --> 00:00:17,170
Pocket watch. Still ticking.

7
00:00:17,800 --> 00:00:19,780
Treasury crest. They're close.

8
00:00:21,750 --> 00:00:22,530
Too close.

9
00:00:22,890 --> 00:00:25,350
Lucky for me, Horlicks forgets...

10
00:00:26,050 --> 00:00:26,970
...he's stuffed.

11
00:00:30,150 --> 00:00:32,370
Found the Ledger, and the stolen gold.

12
00:00:32,890 --> 00:00:34,980
That shadow outside stepped back.

13
00:00:37,000 --> 00:00:39,080
Book's safe. Brass one's my fee.

14
00:00:39,400 --> 00:00:41,310
First ferry's at seven, Kopi.

15
00:00:43,300 --> 00:00:44,460
Book goes back.

16
00:00:45,000 --> 00:00:45,980
Shadow's out there.

17
00:00:47,100 --> 00:00:48,650
Still owe the city a lamp.
```

## 7. Shot Take Log (`gemini-omni-1.2-flash`, `1080p`)

| Shot | Take | Size | Status | Notes |
| :--- | :--- | ---: | :--- | :--- |
| S1 | `S1_take01.mp4` | `13.64 MiB` | **Final** | Single lantern pull off iron hook, bare hook stays empty, native snap/footsteps retained |
| S2 | `S2_take01.mp4` | `13.70 MiB` | **Final** | Slow backward track; shutter eyes blink and recoil; unflipped for chirality |
| S3a | `S3a_take01.mp4` | `8.62 MiB` | **Final** | Tail-trimmed to `66f` to cut static hold |
| S3b | `S3b_take01.mp4` | `7.28 MiB` | Superseded | Static watch macro; replaced in `v4` for stronger ambush transition |
| S3b | `S3b_take02.mp4` | `9.90 MiB` | **Final** | Rising vapor, heavy boot ripples, wererat silhouette and blade dim dial with native splash |
| S4a | `S4a_take01.mp4` | `17.20 MiB` | **Final** | Exact `4+2` wererats; tail-trimmed to `102f` before late left-edge morphs |
| S4b | `S4b_take01.mp4` | `8.05 MiB` | **Final** | Locked chirality; lantern-only ROI bloom avoids white muzzle spill |
| S5 | `S5_take01.mp4` | `13.82 MiB` | Superseded | Rendered before fixing Monday's height (`S5` keyframe `v2`) |
| S5 | `S5_take02.mp4` | `13.04 MiB` | Superseded | Rendered from `S5` keyframe `v4` (Monday fixed; foreground wererat still small) |
| S5 | `S5_take03.mp4` | `14.98 MiB` | Superseded | Rendered from `S5` keyframe `v5` (replaced in `v6` after leg proportion & prop continuity upgrades) |
| S5 | `S5_take04.mp4` | `15.03 MiB` | Superseded | Rendered from `S5` keyframe `v10` (unlocked voodoo ledger flip worked; superseded due to hallucinated floating red crowbar) |
| S5 | `S5_take05.mp4` | `14.03 MiB` | **Final** | Rendered from `S5` keyframe `v11` (Monday `0.97` legs, grounded dark-steel crowbar, matte non-glowing `S6` armillary, unlocked voodoo ledger flipping open cleanly with zero clasp flash; trimmed `0.55s–7.80s`) |
| S6 | `S6_take01.mp4` | `13.47 MiB` | **Final** | Tail-trimmed `0.75s` early so Horlicks's ears stay unclipped |
| S7 | `S7_take01.mp4` | `16.39 MiB` | **Final** | Pre-cropped `1080p` knees-up anchor; tracked window eyes added in post at `46.85s` |

## 8. Key Technical Learnings

- **Break edit-anchoring stalls with Pillow + 1 cleanup pass:** Prompt-only edits returned nearly identical pixels when resizing Monday in `S5` keyframe `v3`. Physically cutting, scaling (`1.28×` then `1.38×`/`1.48×`), and pasting in Pillow first, followed by one `gemini-nano-banana-3` cleanup pass, fixed scale and blended seams cleanly.
- **Keep VFX masks tight and verify visually:** A global `luma > 0.50` bloom on `S4b` turned Horlicks's cream muzzle white; an elliptical ROI `(440, 810)` with a hard cutoff at `x=840` isolated the lantern. An automated bright-pixel centroid on `S5` drifted onto orange cat fur (`x=1067` instead of `935`); always verify with a coordinate grid and zoomed crops.
- **Prefer global desaturation over HSV selective-color masks:** On moving ink-wash footage (`S7`), global `-65%` cool slate desaturation plus a soft warm radial lantern lift avoided shimmering edges and haloing.
- **Guard fractional powers in NumPy Foley:** Float32 `np.sin(np.pi * 1.0)` returns `-8.74e-8`, turning `** 1.4` into `NaN` inside audio buffers. Clamp with `np.maximum(..., 0.0)` and assert `np.isfinite(arr).all()` before writing WAVs:

```python
# Float32 np.sin(np.pi * 1.0) evaluates to -8.74e-8, so ** 1.4 yields NaN.
coat_env = np.maximum(np.sin(np.pi * np.clip(tc / 0.22, 0.0, 1.0)), 0.0) ** 1.4
coat = fft_bp(pink(nc, rng), 280, 2600) * coat_env * 0.62

def gentle_deess(clip: np.ndarray) -> np.ndarray:
    """Attenuate 5.5-8.5 kHz sibilant band (-3.8 dB) without dulling air."""
    sib = v4.fft_bp(clip, 5500.0, 8500.0)
    return clip - sib * 0.35

def write_wav(path, arr: np.ndarray) -> None:
    assert np.isfinite(arr).all(), f"NaN/Inf in {path}"
    pcm = (np.clip(arr, -0.99, 0.99) * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())
```
- **Avoid Windows `stderr=PIPE` deadlocks:** Streaming raw video frames into `ffmpeg` `stdin` while capturing `stderr=PIPE` can fill the 64 KB buffer and stall; pass `stderr=subprocess.DEVNULL` or drain in a thread.
- **Invoke CLI JSON via Python argv lists on PowerShell 5.1:** Inline PowerShell quoting strips nested quotes inside `--body '{"response_format":...}'`; `subprocess.run([...])` passes JSON verbatim.
- **Audit the rendered film, not just the script:** Watching the rendered `v3` cut caught a `110 ms` VO overlap, the `"SPECIE"` crate wording, `S6`'s ear crop, and the late horn entrance. Checking the `v4` cut with a fresh reader exposed the overly dense Inside-Job twist and led straight to the simpler `v5` cut.

## 9. Revision History & Team Contributions

- **From `v1` (`0:21` cut) to `v2` (`55.71s`, `138.57 MiB`):** Kept the earlier `0:21` Gemini cut intact as `v1` (`UdMxbyl7_Xk`) and built a new directed short. Deduplicated 3 shared stills via SHA-256 (`S1`, `S3a`, `S6`); built Giant Horlicks turnaround sheet; canonized wererats; replaced `S5` keyframe `v1` garbled ledger text and added `S3b`, `S4b`, and `S7`; cast `voice_4bwzuwi3repd`; tested `Hor-licks`; rendered initial 9 takes plus `S5_take02` after scaling Monday.
- **Transition Upgrade (`v3`):** Replaced flat cream flash and empty black pause with 3 ink-wash impact frames (`IF1–IF3`), strict `S4b` lantern ROI bloom, `S5` lantern-first radial reveal, and layered physical Foley. Caught and fixed the float32 `NaN` audio bug.
- **Critic & Writer Overhaul (`v4`, `53.87s`, `172.81 MiB`):** Added `S3b_take02` boot/blade shadow reveal, `S4a` Dutch tilt push-in, `S5_take03` (`S5` keyframe `v5`), early horn tease, `S6` ear-safe trim and kitten `Mew.`, and `S7` blinking archway eyes over `lore.nogoo9.xyz` credits. Tested the Inside-Job Twist script.
- **Final Simplification (`v5`, `53.87s`, `172.85 MiB`):** Dropped the multi-step conspiracy for the clean bounty/recovery spine after a 5-agent review. Added mechanical pocket-watch ticks (`14.95–20.00s`), `5.5–8.5 kHz` de-esser on `S6`, high-passed `Mew.`, re-timed and sub-pixel centered `S7`'s window eyes (`46.85s`, half-spacing `dx_eye=4.6 px`), published 17-cue SRT, and shipped initially as `fFWbBkWLRCw`.
- **`S5` Proportion & Prop Retake (`v6`, `53.87s`, `172.00 MiB`):** Rebuilt `S5` keyframe through `v6–v11`: fixed Monday's `legs / (head+torso)` ratio from `0.70` to `0.97` (canon `0.96`, keeping `3.2 m` as Giant Horlicks's lore height), matched the crate's brass armillary to `S6` with zero glow, removed the ledger padlock/chain and added violet-magenta voodoo smoke (skipped `v8` begging-rat and `v9` dangling-rat tests to keep `S5` clean and full-scale), and fixed a hallucinated floating red crowbar back to `v5`'s grounded dark-steel pry bar. Shot `S5_take05.mp4` (trimmed `0.55s–7.80s`) with a centered `1.0→1.03×` micro-push so both the window exit and open ledger stay inside frame; replaced YouTube upload with `CT_lCtfAr3g`.

### Specialist Team Roster

| Role | Focus |
| :--- | :--- |
| **Producer / Coordinator** | Asset intake, prompt orchestration, Pillow edit-anchoring fixes, Python/NumPy/`ffmpeg` assembly, publishing, and archival QA |
| **Noir Story Writer** | Night-blindness setup, lamp-borrowing callback, removing captioning VO, cutting cartoon Foley |
| **Short Film Director** | Runtime pacing, `S1` iron-snap pause timing, smash-cut breath, final greenlight |
| **Visual Continuity QA** | Anatomical-vs-viewer chirality locks, sewn-shut mouth verb bans, `S7` pre-crop, verbatim stencil/ledger locks |
| **Sound & Voice Lead** | Continuous split-take TTS, `24→48 kHz` resampling, `lyria-4` score arc, J-cuts, `-14 LUFS` target |
| **Offline Finishing Editor** | `bt709/tv` normalization, `-frames:v` trims, dual-Gaussian ROI bloom, `S7` A/B grade, supersampled typography |
| **Festival Film Critic** | Cold audit of rendered `v3` strips & audio; caught `110 ms` VO overlap, ear crop, late horn; proposed `S3b` shadow and `S7` window eyes |
| **Noir Screenplay Writer** | Unpacked prop contradictions across `S5`/`S6`, shaped the `v4` rewrite and helped pare `v5` back to one clear heist |
