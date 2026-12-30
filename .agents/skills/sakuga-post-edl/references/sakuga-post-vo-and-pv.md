# Local `$0` *Sakuga* Post-Edit, Minimal PV, VO Ducking & Dual Subtitles

Everything in this stage runs **locally at `$0`** (`ffmpeg` + Pillow + `uv run scripts/pv_composer.py`). Never overwrite raw masters or prior PV versions.

---

## 1. *Sakuga* Speed-Ramp Rhythm (Cutting `30.0s -> 20.42s`)

Raw AI extension chains include floaty recovery pauses and `~1.0-1.5s` seam holds. Turn them into real anime velocity by pairing fast connectors (`1.45x-2.05x`) with **3 purposeful brakes (`0.78x-0.82x`)**:

| Technique | Verified `EXP-10` Value | Purpose |
| --- | --- | --- |
| Dead-hold / seam trim | `1.0-2.1s @1.65x`, `4.5-5.85s @1.75x`, `11.80-13.35s @2.05x` | Removes AI float and `--extend` seam lag. |
| Purposeful apex brakes | `8.95-9.85s @0.78x` (backflip), `21.48-22.40s @0.78x` (slam), `25.00-25.60s @0.82x` (petal apex) | Gives silhouette reads and dramatic weight. |
| Pre-slam audio vacuum | `120ms` digital-zero (`8ms` taper down) ending at slam frame | Makes impact feel `2x` louder without clipping. |
| Peak impact grammar | **`2f` stark flash** (`dark` then `cream` thresholded w/ crimson border) + **`3f` hit-stop** + `1.35x` hit burst | Signature theatrical clash hit (`t=14.04s`). |
| Seamless loop seam | `0.50s` `xfade` + `acrossfade`, normalized `-14.0 LUFS / -1.5 dBTP / LRA 11` | Clean replay with zero click or jump. |

**Audio caveat:** Speeding up ambient crackles via `atempo` (`1.5x-2.0x`) leaves a faint zippy texture between `0:04-0:12`. Under loud music/VO it hides cleanly; for quiet dialogue scenes, swap in a `1.00x` stereo wind bed instead.

---

## 2. Minimal Character Intro PV Rules (What Worked vs. What Cluttered)

**Lesson from `PV v1 -> v2 -> v3 -> v4`:**
- **Avoid floating wiki/dossier cards** (`PV v2`): Even well-placed edge cards with portrait thumbs distract from fast choreography.
- **Keep `v1`/`v4`'s clean minimal layout:**
  1. **Opening lower-third (`0.15-4.40s`):** Left-aligned serif name + thin crimson bar + brass rule + canon epithet/location, backed by a **soft dark horizontal gradient** (`600x120`, alpha `204 -> 0`) for mobile contrast.
  2. **Mid-action epigraph (`5.15-7.40s`):** Compact top-left 2-line tag over Brake #1 — **always add a feathered 2D dark backing gradient** so thin brass lettering pops cleanly over pale stone arches (`PV v4` fix!).
  3. **Clear drop window (`13.92-16.70s`):** Zero text overlays during the `120ms` vacuum + guitar/taiko slam!
  4. **Closing title (`16.80-19.95s`):** Centered lower-third over soft bottom gradient.
  5. **Persistent watermark (`0.00-end`):** Subtle `<your-domain>` bottom-right (`15px` monospace, `~57%` ivory w/ `1px` dark shadow).

---

## 3. Music Drop Lock & Custom-Voice VO Rules

- **Frame-lock the music drop:** Slice your `lyria-4` WAV so its main drop (e.g., `score.wav` @ `00:25.00`) lands **dead-on** the `2f` slam flash (`t=14.04s`) immediately after a `120ms` digital-zero cut on the pre-drop bed.
- **Canon VO voice (`gemini-3.8-flash-tts`):** Reuse your character's locked custom voice ID (`voice_<id>`), keep `--style` cues short per beat (`"dry, unhurried, matter-of-fact"`), never put stage directions inside verbatim text, and apply phonetic spellings for invented names (e.g., `Koh-pee`, `Hor-licks`).
- **Character tone discipline:** Dry, minimal noir beats outperform hyped shounen speeches (user picked **Option B**: *"Monday. The Daylight Witch."* / *"Severe night blindness. Bad hour for a courtyard."* / *"Let's get this over with."*).
- **Mandatory audio DSP:** Resample `24 kHz -> 48 kHz`, apply `highpass=f=90,deesser=i=0.32:m=0.45:f=0.55:s=o`, duck music smoothly to **`0.38x`** (`120ms` att / `300ms` rel) and SFX to **`0.52x`** under VO, and **listen/verify every stem before muxing**.

---

## 4. Dual Subtitle Delivery (`.srt` + Soft-Sub + Styled Hard-Sub)

Always measure exact speech onset/offset and **internal deadpan pauses** (`≥0.15s` below `1.5%` peak) before writing captions so subtitles snap like real broadcast anime.

1. **Generate `.srt` + styled `.ass` (cross-platform `--font serif` default; override with `"Palatino Linotype"` on Windows, `"Palatino"` on macOS, or `"Liberation Serif"` on Linux; `MarginV=16` on `720p`):**
   ```sh
   uv run scripts/pv_composer.py vo-subs \
     --cue "vo_b1.wav|0.55|Monday.||The Daylight Witch." \
     --cue "vo_b2.wav|5.15|Severe night blindness.||Bad hour for a courtyard." \
     --cue "vo_b3.wav|17.25|Let's get this over with." \
     --out-srt pv.srt --out-ass pv.ass --output subs.json
   ```
   *(Verify cue placement against opening/closing titles — `MarginV=16` at `26px` on `1280x720` clears both the left lower-third and centered closing title with zero jumping!)*
2. **Ship BOTH versions (never overwrite clean master):**
   - **Web / YouTube / VLC (soft-subbed):** lossless `-c:v copy -c:a copy -c:s mov_text` + matching-basename `.srt` sidecar.
   - **X / Instagram / TikTok (hard-subbed):** `-vf "ass='...'" -c:v libx264 -crf 17 -c:a copy`.
   ```sh
   uv run scripts/pv_composer.py mux-subs \
     --src pv_v4.mp4 --srt pv_v4.srt --ass pv_v4.ass \
     --out-soft pv_v4_softsub.mp4 --out-hard pv_v4_hardsub.mp4 --output mux.json
   ```
