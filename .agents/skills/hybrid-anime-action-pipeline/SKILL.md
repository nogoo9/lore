---
name: hybrid-anime-action-pipeline
description: >-
  Consolidated playbook and CLI for producing pose-locked AI anime action shots
  and character intro PVs by pairing free/CC control clips (OpenPose/Depth),
  ephemeral RunPod Wan 2.2 Fun VACE A14B FP8 rendering (ComfyUI), Gemini Omni
  1.2 Flash V2V polish and 30s extension chains, and local sakuga post-edit
  (speed ramps, 120ms audio vacuum, impact flashes, VO ducking, dual SRT/ASS
  subtitles). Use when building fast humanoid combo/dodge/fight scenes,
  deciding between Omni vs Wan VACE vs NB3/Pillow, bootstrapping or terminating
  an ephemeral RunPod ComfyUI GPU, fixing OpenPose/Depth drift, or cutting a
  seamless looping anime PV.
---

# Hybrid Anime Action Pipeline

## Overview

Do **not** run everything inside ComfyUI. Use each tool for the single job it wins:

| Stage | Tool | When to Use |
| --- | --- | --- |
| Model sheets, single-view refs, background plates | Built-in NB3 (`$0`) + `pillow-edit-anchoring-fix` (+ paid `gemini-api image` fallback only after approval) | Locked identity sheets, BFS flood-cleaned single-view refs, painted environment plates. |
| Narrative shots, quadrupeds, giant creatures, final style/SFX polish, `30s` extensions | **`gemini-omni-flash-api`** (`gemini-omni-1.2-flash`) | Non-human anatomy (DWPose breaks on quadrupeds/monsters), `48 kHz` native SFX, V2V polish, multi-turn `--extend` up to `30.0s`. |
| Frame-exact humanoid combos, dodges, spinning kicks | **ComfyUI + `Wan 2.2 Fun VACE A14B` FP8** on ephemeral RunPod `A100-SXM4-80GB` | Multi-beat choreography where Omni `--video-reference` approximates or drops limbs. |
| *Sakuga* timing, loops, minimal PV titles, VO ducking, dual subtitles | Local **`ffmpeg` + Pillow** (`scripts/pv_composer.py`, `$0`) | Speed-ramps, dead-hold trimming, `120ms` digital-zero vacuum, `2f` impact flashes, `3f` hit-stop, crossfade loops, `.srt`/`.ass` export. |

Proven on *Blood Moon Causeway* (`Monday v9`, `EXP-01..10`, `PV v1..v4`): **`$1.92` settled RunPod bill** (`$1.91` GPU + `$0.01` ephemeral disk on `A100-SXM4-80GB`, terminated at `$0/hr`; live `/v2/billing`) produced a `30.0s` seamless *Ufotable*/*Castlevania* fight loop and dual-subtitled `20.42s` Character Intro PV.

## Knowledge Base & Reference Router

Load only the reference file needed for the current task:

- **Master consolidated findings, benchmark ledger (`EXP-01..10`, `PV v1..v4`), `H1–H5` verdicts, 12 bug fixes, cost math, clip scouting, `POD-02` roadmap:** [references/knowledge-base.md](./references/knowledge-base.md)
- **Ephemeral RunPod GPU setup, `44.15 GB` HF manifest, `cw3nka7d08` bypass, SSH `PATCH` fix, teardown:** [references/runpod-ephemeral-rig.md](./references/runpod-ephemeral-rig.md)
- **Control extraction (`OpenPose` vs `Depth` mismatch law, `30px` pillar crop, `4-step` vs `20-step`, single-view ref prep):** [references/control-extraction-and-vace.md](./references/control-extraction-and-vace.md)
- **Omni 1.2 Flash direct V2V polish, painted BG + tracking pan, integer-second `-an` trim, 3-turn `--extend` to `30.0s`:** [references/omni-v2v-polish-and-extend.md](./references/omni-v2v-polish-and-extend.md)
- **Local `$0` *sakuga* speed-ramp, `120ms` vacuum + `2f` flash + `3f` hit-stop, minimal PV titles, VO ducking, `.srt`/`.ass` dual export:** [references/sakuga-post-vo-and-pv.md](./references/sakuga-post-vo-and-pv.md)
- **Sakuga Choreographer & Frame-Speed EDL guide (`2 fps` labeled sheets, `0.48x–2.65x` velocity contrast, hit-stops, decay shakes, punch-zooms, sub-bass drops, 2-stem score lock, `POD-02` `L40S`/scale learnings):** [references/sakuga-choreographer.md](./references/sakuga-choreographer.md)
- **Multi-camera 3D previs, scale locking & anti-patterns ledger (saved `.blend` 4–5 angle packs, Start+End keyframes, extreme `4×–6×` scale anchors, 180° axis & weather parity, 10 verified failure modes):** [references/multi-camera-previs-and-antipatterns.md](./references/multi-camera-previs-and-antipatterns.md)
- **Verified ComfyUI API workflow JSONs:** [assets/wan22_vace_pose_20step.api.json](./assets/wan22_vace_pose_20step.api.json) (winner) and [assets/wan22_vace_pose_4step.api.json](./assets/wan22_vace_pose_4step.api.json) (fast draft).

## Dependencies

Reuse installed skills instead of reimplementing their APIs:

- **`gemini-omni-flash-api`** — Omni 1.2 Flash V2V (`--video` + `--image`), `--extend`, `--previous-interaction-id`, integer-second duration constraint.
- **`gemini-api-cli`** — `gemini-api image`, `gemini-api video`, `gemini-api tts` (`gemini-3.8-flash-tts`), `gemini-api music` (`lyria-4`), `gemini-api transcribe`.
- **`ai-short-film-studio`** — Story bible, *e-konte* beat sheets, camera geometry, anti-flat composition, QA triad, and chase-scene rules.
- **`pillow-edit-anchoring-fix`** — Single-view crop, BFS flood-cleaning guide lines onto flat `#292B37`, and cut/scale/paste edit-anchoring fixes.

## Config Separation (Do Not Mix Secrets With Repo Config)

Keep reusable skill files agnostic. Store project and runtime values outside this skill folder:

- **Committed project config (non-sensitive):** `.agents/config/project-production.json` — site watermark, repo slug, character voice IDs (`voice_<id>`), pronunciation locks, and video/subtitle defaults. Read this before running TTS, PV overlays, or subtitle exports.
- **Gitignored runtime/account state:** `.agents/local/runpod.local.json` (template: `.agents/config/runpod.local.example.json`) — pod IDs, cloud/account type, budget cap, and billing history. Never commit this file.
- **Secrets / API keys:** Environment variables only (`RUNPOD_API_KEY`, `GEMINI_API_KEY`). Never write keys into either JSON file.

## Hard Safety Gates

1. **Pre-spend prompts (always pause for user confirmation):**
   - Before starting any paid RunPod GPU (show live stock, cloud tier, and `$/hr` first).
   - Before invoking paid `gemini-api image` fallback (always try built-in `$0` NB3 first; on `HTTP 503`, wait `15s` and retry **once**).
   - Before any Omni video render **`>360p`** (`720p`, `1080p`, `4k`).
2. **Auto-terminate guard:** Every pod run in `scripts/vace_pipeline.py` enforces `--max-usd` (required, no silent default). If estimated spend reaches `--max-usd` or a fatal pod failure occurs, the script calls `DELETE /v2/pods/{id}` and verifies `ACTIVE PODS: 0`.
3. **Secret hygiene:** Read `RUNPOD_API_KEY` from process/User environment only. Never echo, log, commit, or write it to disk.
4. **No overwrites & preview first:** Save outputs with new version suffixes (`v1`, `v2`, `v3`, `v4`). Always inspect control clips (`OpenPose`/`Depth`) before diffusion and new plates/keyframes before video generation.

## Install (`skills.sh`)

```sh
npx skills add nogoo9/lore --skill hybrid-anime-action-pipeline
```

## Quick Start

Run commands from the skill directory (examples use POSIX `\`; on Windows PowerShell use single lines or `` ` ``):

```sh
# 1. Read-only RunPod preflight (balance, active pods, live GPU stock) — $0
export RUNPOD_API_KEY="<your-runpod-api-key>"   # PS: $env:RUNPOD_API_KEY="..."
uv run scripts/vace_pipeline.py pod-status --output status.json

# 2. Prep clean single-view reference & pillar-free 81f control clip locally — $0
uv run scripts/vace_pipeline.py prep-video --src raw.mp4 --start 9.50 --dur 4.72 --speed 1.40 \
  --crop 1280:738:0:170 --frames 81 --fps 24 --out-mp4 combo_81f.mp4 --output prep_vid.json

# 3. After approved pod boot & bootstrap_pod.sh, check ComfyUI nodes + weights
uv run scripts/vace_pipeline.py check --url https://<POD_ID>-8188.proxy.runpod.net --output check.json

# 4. Extract body-only OpenPose (+ optional Depth), scaled strictly to 832x480
uv run scripts/vace_pipeline.py controls --url https://<POD_ID>-8188.proxy.runpod.net \
  --clip combo_81f.mp4 --mode pose --fps 24 --out-dir outputs/controls --output ctrl.json

# 5. Draft cheap (4-step LightX2V, ~$0.05) -> finalize clean (20-step, ~$0.29)
uv run scripts/vace_pipeline.py run --url https://<POD_ID>-8188.proxy.runpod.net --pod-id <POD_ID> \
  --exp EXP-04 --ref character_ref.png --control ctrl_pose.mp4 \
  --prompt-file prompt.txt --width 832 --height 480 --frames 81 --fps 24 --seed 4201 --no-lightning \
  --rate-hr 2.19 --max-usd 5.00 --terminate-on-error --out-dir outputs --output exp04.json

# 6. Trim exact integer 3.000s (-an) for Omni V2V, then terminate pod IMMEDIATELY
uv run scripts/vace_pipeline.py trim-omni --src outputs/EXP-04.mp4 --start 0.20 --seconds 3 --fps 24 \
  --out-mp4 outputs/EXP-04_trim_3s_72f.mp4 --output trim.json
uv run scripts/vace_pipeline.py pod-terminate --pod-id <POD_ID> --output term.json
```

## Utility Scripts

- **`scripts/bootstrap_pod.sh`** — LF-clean idempotent pod setup: locates ComfyUI, installs `aria2`, `comfyui_controlnet_aux`, `ComfyUI-DepthAnythingV2`, `lazy_loader`, and `onnxruntime-gpu`, then pulls all `44.15 GB` of verified `Comfy-Org/Wan_2.2_ComfyUI_Repackaged` weights via `aria2c -x 16`.
- **`scripts/vace_pipeline.py`** — Pure stdlib CLI (`uv run`, all subcommands require `--output <json>`):
  - `pod-status`: Read-only balance, active pods, and live GPU stock/rates.
  - `pod-terminate`: Hard `DELETE /v2/pods/{id}` + verifies `ACTIVE PODS: 0`.
  - `prep-video`: Crops, speed-ramps, strips audio (`-an`), and enforces even `832x480` frames.
  - `trim-omni`: Extracts exact integer-second `-an` slice (`72f` @ `24 fps` for `3s`) for Omni V2V.
  - `check`: Verifies ComfyUI `/object_info` nodes, Wan 2.2 weights, and LoRAs.
  - `upload`: Multipart-uploads local reference PNGs and control MP4s to ComfyUI `input/`.
  - `controls`: Extracts body-only `OpenposePreprocessor` and/or `DepthAnythingV2Preprocessor` with mandatory `ImageScale(width, height)`.
  - `run`: Executes native `WanVaceToVideo` + `TrimVideoLatent` + dual `KSamplerAdvanced`, saves exact API JSON, logs wall time & `$`, auto-terminates pod if `--max-usd` is reached or fatal error occurs.
  - `showcase`: Builds a `1280x720` 2x2 comparison MP4 (`Source | OpenPose | VACE | Final Omni`) with audio.
  - `build-loop`: Creates a seamless AV crossfade loop MP4 (`--crossfade 0.50`) without overwriting raw source.
- **`scripts/pv_composer.py`** — PEP 723 (`pillow`) local `$0` post-edit helper (`uv run`, all subcommands require `--output <json>`):
  - `vo-subs`: Measures exact speech edges and internal pauses in TTS `.wav` stems, emitting broadcast-split `.srt` and styled serif `.ass` (`--font` defaults to cross-platform `serif`).
  - `mux-subs`: Produces both lossless soft-subbed MP4 (`-c copy`, `mov_text`) and styled hard-subbed MP4 (`ass=`, `-c:a copy`).
  - `stark-flash`: Generates a `2f` high-contrast dark/cream impact frame PNG with crimson border for `sakuga` peak strikes.
- **`scripts/make_contact_sheets.py`** — PEP 723 (`pillow`) helper that extracts labeled `2 fps` `4×5` contact sheets (`t=XX.XXs` badges) for the [sakuga choreographer](./references/sakuga-choreographer.md) EDL review.

## Rate Limiting

RunPod REST API v2 enforces **minute, hour, and day rate-limit windows** with `Retry-After` headers and `HTTP 429` responses (per `docs.runpod.io`). `scripts/vace_pipeline.py` enforces:

- Cross-process lock file (`~/.cache/hybrid_anime_action.lock`) using `time.monotonic()` defaulting to **`1.0` req/s** for REST API v2 calls.
- Exponential backoff with jitter on `5xx` (logs attempts to `stderr`).
- Dedicated `RateLimitError` on `HTTP 429` honoring `Retry-After`.
- Full HTTP response body printed/logged on non-retriable `400`/`403`/`404` errors.
- ComfyUI `/history/{id}` polling fixed at **`4s`**.

## Common Mistakes

1. **Feeding `Depth` across mismatched body proportions:** A muscular male depth volume overwrote `Monday v9`'s slender build, glasses, bob, and hat brim (`1/5` ID in `EXP-02`, `3/5` in `EXP-03`). Use **`OpenPose` body-only** for mismatched silhouettes.
2. **Finalizing with `LightX2V` 4-step LoRA:** Fast and cheap (`$0.05`/clip) for seed/framing drafts, but adds translucent cloak smear. Always render the final VACE take at **20 full steps, `cfg=3.5`, no LoRA** (`$0.29`/clip).
3. **Double-chaining `VACE -> Omni 360p -> Omni 720p`:** Inherited `EXP-06`'s `0.6s` opening stance hold. Go **straight `EXP-04 -> Omni 720p`** with a painted BG plate and tracking pan.
4. **Adding floating wiki/dossier cards to fast action PVs:** Crowds the choreography. Keep the minimal `v1`/`v4` layout (opening lower-third, small feathered top-left epigraph, closing title, subtle bottom-right watermark) and put extra lore in deadpan VO + dual `.srt`/`.ass` captions.
