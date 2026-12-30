# Omni 1.2 Flash Direct V2V Polish & `30s` `--extend` Chain

Always load **`gemini-omni-flash-api`** and **`gemini-api-cli`** before invoking Omni. Confirm with the user before **any** video call **`>360p`**.

## 1. Direct `VACE -> Omni 720p` Rule (Skip Double-Chaining `360p`!)

Compare our verified runs:
- **`EXP-04 -> EXP-06 (360p) -> EXP-07a (720p)`:** Gorgeous, but inherited `EXP-06`'s `0.6s` frozen opening stance hold and smaller arc/pan.
- **`EXP-04 -> EXP-07b (720p)` direct:** Zero frozen intro, real lateral tracking pan/parallax across the rose window, explosive magenta shockwave ring slamming into damp flagstones, crisp `Monday v9` glasses, and native `48 kHz` SFX in **`84s`**.

**Rule:** Use `360p` to verify prompt wording if unsure; for the final `720p` take, go **straight from the `Wan VACE` 20-step winner (`EXP-04`)**, never chained through an earlier `360p` Omni V2V render.

## 2. Exact Integer-Second `-an` Trim Rule

Omni 1.2 Flash accepts integer-second durations (`"3s"`, `"10s"`, `"7s"`). Always trim your `Wan VACE` output cleanly **before** V2V:

```sh
# Option 1: vace_pipeline.py from sibling skill `wan-vace-runpod`
uv run ../wan-vace-runpod/scripts/vace_pipeline.py trim-omni \
  --src outputs/EXP-04.mp4 --start 0.20 --seconds 3 --fps 24 \
  --out-mp4 outputs/EXP-04_trim_3s_72f.mp4 --output trim.json

# Option 2: standalone ffmpeg (exact 3.000s / 72f @ 24 fps, -an)
ffmpeg -y -ss 0.20 -i outputs/EXP-04.mp4 -frames:v 72 -an -c:v libx264 -crf 16 -pix_fmt yuv420p outputs/EXP-04_trim_3s_72f.mp4
```

Trimming the first `0.20s` removes any static frame-0 ignition lag and produces an exact `72f @ 24 fps` (`3.000s`, `-an`) clip so Omni generates fresh `48 kHz` SFX rather than looping silence.

## 3. Painted Background Plate + Tracking Pan Recipe

1. Generate a **character-free `2K` background plate** (`exp07_gothic_courtyard_bg_plate.jpg`):
   - Try built-in `$0` NB3 first; on `HTTP 503`, wait `15s` and retry **once**.
   - Only after user confirmation, fall back to `1` paid `gemini-api image` (`-m gemini-nano-banana-3 --image-size 2K`).
   - Keep **zero rain overlays**, strong directional moonlight/rose-window rim, damp reflective flagstones, warm braziers for cool/warm separation, and clean depth planes.
2. Pass **three inputs** to Omni V2V (`--body '{"response_format":{"type":"video","duration":"3s"}}'` — do NOT duplicate `--duration` flags):
   - `-i EXP-04_trim_3s_72f.mp4` (pose/timing lock)
   - `-i monday_v9_3q_action_ref.png` (identity lock)
   - `-i exp07_gothic_courtyard_bg_plate.jpg` (environment/lighting lock)
3. Explicitly direct:
   - **Lateral tracking pan & parallax** matching the kick/dash momentum (kills flat static backdrop feel!).
   - **SFX only, zero music/dialogue** (easier to sync your own `lyria-4` score + custom VO in post).
   - **Hard bans:** no rain, no soft watercolor/Miyazaki wash, no missing glasses, no duplicate collar insignia.

## 4. Three-Turn `--extend` Chain to `30.0s` Exact Omni Max

Verified on `EXP-07b -> EXP-08 -> EXP-09 -> EXP-10`:

| Turn | `--previous-interaction-id` | `--body` duration | Cumulative | Verified Highlights |
| --- | --- | --- | ---: | --- |
| Base (`EXP-07b`) | — | `"3s"` | `3.0s` (`72f`) | Duck-dodge -> spin kick -> shockwave slam |
| Turn 1 (`EXP-08`) | `EXP-07b` ID | `"10s"` | `13.0s` (`312f`) | Sparks rebound, double crescent kicks, rose-window backflip |
| Turn 2 (`EXP-09`) | `EXP-08` ID | `"10s"` | `23.0s` (`552f`) | Zero collar `M` bug, tornado roundhouse w/ petals, crater slam |
| Turn 3 (`EXP-10`) | `EXP-09` ID | `"7s"` | **`30.0s`** (`720f`) | Final wand-slash -> slide back onto right-center opening stance |

**Extension recipe tips:**
- Keep passing `-i monday_v9_3q_action_ref.png` if identity drifts, and explicitly tell Turn 3 where to **land and face** so the final frame mirrors `00:00.0` (e.g., *"slide backward onto right-center flagstones with rose window upper-left-center mirroring the opening frame"*).
- Expect brief `0.8-1.5s` dead holds right at `--extend` seams (e.g., `11.8-13.35s`) — trim/speed-ramp them cleanly in local `$0` post-edit rather than burning another extension turn.
- Save every turn's response ID and MP4 under a distinct filename — never overwrite raw masters before building seamless loops.

## 5. Raw Seamless Loop (`build-loop`)

Before aggressive *sakuga* editing, archive a full-length seamless loop with a `0.50-0.55s` AV crossfade seam:

```sh
# Option 1: vace_pipeline.py from sibling skill `wan-vace-runpod`
uv run ../wan-vace-runpod/scripts/vace_pipeline.py build-loop \
  --src outputs/EXP-10_ext30s_from_EXP09_720p.mp4 --crossfade 0.55 \
  --out-mp4 outputs/EXP-10_SEAMLESS_LOOP_29_45s_720p.mp4 --output loop.json

# Option 2: standalone ffmpeg acrossfade=d=0.55 (audio) + xfade=duration=0.55 (video)
```
