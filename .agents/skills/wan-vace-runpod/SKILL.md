---
name: wan-vace-runpod
description: >-
  RunPod ephemeral GPU + ComfyUI Wan 2.2 Fun VACE A14B FP8 pipeline for
  frame-exact pose-locked humanoid anime combos, dodges, and spinning kicks. Use
  when booting/bootstrapping/terminating an ephemeral RunPod GPU, extracting
  body-only OpenPose vs. Depth controls, running 4-step LightX2V drafts or
  20-step clean VACE renders, or checking RunPod stock, billing, and --max-usd
  auto-terminate guards.
---

# Wan 2.2 Fun VACE on Ephemeral RunPod

Use this skill strictly for **frame-exact humanoid choreography** where video-model `--video-reference` drops or approximates limbs. For giant monsters, `4×–6×` scale duels, or narrative shots, use **`action-3d-previs`** + **`omni-action-video`** instead.

## References, Scripts & Verified Workflows

- **Ephemeral pod boot, `44.15 GB` HF manifest, `ComfyUI-Manager` bypass, SSH `PATCH` fix, teardown:** [references/runpod-ephemeral-rig.md](./references/runpod-ephemeral-rig.md)
- **Control extraction (`OpenPose` vs `Depth` mismatch law, `30px` pillar crop, `4-step` vs `20-step`, single-view ref prep):** [references/control-extraction-and-vace.md](./references/control-extraction-and-vace.md)
- **Bootstrap script (LF line endings):** [scripts/bootstrap_pod.sh](./scripts/bootstrap_pod.sh)
- **Headless CLI (`uv run`, pure stdlib, rate-limited):** [scripts/vace_pipeline.py](./scripts/vace_pipeline.py)
- **ComfyUI API templates:** [assets/wan22_vace_pose_20step.api.json](./assets/wan22_vace_pose_20step.api.json) (final) · [assets/wan22_vace_pose_4step.api.json](./assets/wan22_vace_pose_4step.api.json) (fast draft)

## Safety & Config Rules

- Read `RUNPOD_API_KEY` from environment variables only — **never print, log, or write keys to disk**.
- Store private pod IDs, cloud/account tier, and billing logs in gitignored `.agents/local/runpod.local.json` (template: `.agents/config/runpod.local.example.json`).
- **Always pause for pre-spend confirmation** after showing live stock, cloud tier, and `$/hr`.
- Run `python3 -c 'import torch; assert torch.cuda.is_available()'` **before** pulling `44 GB` of weights (some SXM4 hosts hit `Error 802`).
- Every `run` call requires `--max-usd` (no silent default) and `--terminate-on-error`. Terminate immediately after pulling outputs and verify `"active_pods": 0`.
- Export raw `dwpose_keypoints.json`, alpha masks, ungraded `CRF ≤ 16` passes, ComfyUI JSON, and unmixed stems before termination (see **`action-3d-previs`** Cloud Offload checklist).

## Quick Start

```sh
# 1. Read-only preflight ($0) — set RUNPOD_API_KEY in env first
uv run scripts/vace_pipeline.py pod-status --output status.json

# 2. Local clip prep ($0): crop pillars, speed-ramp, strip audio (-an), even 832x480
uv run scripts/vace_pipeline.py prep-video --src raw.mp4 --start 9.50 --dur 4.72 --speed 1.40 \
  --crop 1280:738:0:170 --frames 81 --fps 24 --out-mp4 combo_81f.mp4 --output prep_vid.json

# 3. After approved boot + bootstrap_pod.sh, verify nodes & weights
uv run scripts/vace_pipeline.py check --url https://<POD_ID>-8188.proxy.runpod.net --output check.json

# 4. Extract body-only OpenPose strictly scaled to 832x480
uv run scripts/vace_pipeline.py controls --url https://<POD_ID>-8188.proxy.runpod.net \
  --clip combo_81f.mp4 --mode pose --fps 24 --out-dir outputs/controls --output ctrl.json

# 5. Final 20-step clean render (no LoRA, cfg=3.5), auto-terminate guard
uv run scripts/vace_pipeline.py run --url https://<POD_ID>-8188.proxy.runpod.net --pod-id <POD_ID> \
  --exp EXP-04 --ref character_ref.png --control ctrl_pose.mp4 \
  --prompt-file prompt.txt --width 832 --height 480 --frames 81 --fps 24 --seed 4201 --no-lightning \
  --rate-hr 2.19 --max-usd 5.00 --terminate-on-error --out-dir outputs --output exp04.json

# 6. Trim exact integer-second -an slice, then terminate IMMEDIATELY
uv run scripts/vace_pipeline.py trim-omni --src outputs/EXP-04.mp4 --start 0.20 --seconds 3 --fps 24 \
  --out-mp4 outputs/EXP-04_trim_3s_72f.mp4 --output trim.json
uv run scripts/vace_pipeline.py pod-terminate --pod-id <POD_ID> --output term.json
```

## Rate Limiting

RunPod REST API v2 enforces minute/hour/day limits with `Retry-After` / `HTTP 429`. `vace_pipeline.py` enforces a cross-process `1.0` req/s lock (`~/.cache/hybrid_anime_action.lock`), exponential backoff with jitter on `5xx`, strict `RateLimitError` on `429`, and `4s` ComfyUI history polling.

## Sibling Skills (By Name)

- Polish outputs via **`omni-action-video`**, finish speed-ramps/audio/subs via **`sakuga-post-edl`**, and prep single-view refs via **`pillow-edit-anchoring-fix`**.

## Install

```sh
npx skills add nogoo9/lore --skill wan-vace-runpod
```
