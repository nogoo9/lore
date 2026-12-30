---
name: anime-action-studio
description: >-
  Composite orchestrator and router for end-to-end anime action sequences,
  multi-character duels, giant-vs-small fights, chases, and character moveset
  showcase PVs. Use when starting a multi-stage fight/action project, deciding
  which specialized skill or subagent to invoke (fight-ekonte-director,
  action-3d-previs, wan-vace-runpod, omni-action-video, sakuga-post-edl, or
  pillow-edit-anchoring-fix), checking pre-spend safety gates, or consulting
  proven hybrid pipeline benchmarks and cost math.
---

# Anime Action Studio (Composite Orchestrator)

Do **not** cram every stage into one tool or prompt. Route each task to the exact leaf skill and subagent that owns it.

## 1. Skill & Subagent Routing Matrix

| Task / Symptom | Load Leaf Skill | Spawn Subagent (Optional) | Cost Tier |
| --- | --- | --- | --- |
| Pick fight style (`Dragon Ball`, `Castlevania`, `Vinland Saga`, CQC, Wuxia, Aerial, Chase, Profile PV), design camera/tempo/transition blueprint, audit previs mockups, or diff-review final video vs. previs | **`fight-ekonte-director`** | **`fight-ekonte-artist`** *(Mode A/B/C; read-only)* | `$0` |
| Block multi-camera `.blend` previs, hand-block kicks/flips, lock `4×–6×` titan-vs-human scale, verify ground contact/axis, or export zero-GPU 3D sidecars before pod teardown | **`action-3d-previs`** | — | `$0` local |
| Clean single-view character refs, BFS flood-fill backgrounds, or cut/scale/paste edit-anchoring fixes | **`pillow-edit-anchoring-fix`** *(standalone sibling)* | — | `$0` local |
| Frame-exact humanoid martial-arts combo via ComfyUI + `Wan 2.2 Fun VACE A14B` FP8 on ephemeral RunPod GPU (`OpenPose`, `4-step` draft / `20-step` final, auto-terminate) | **`wan-vace-runpod`** | — | Paid GPU (`--max-usd` required) |
| Narrative shots, giant monsters, `START+END` keyframe interpolation, empty off-hand / anti-orb / no-raw-3D-MP4 combat prompts, `30s` `--extend` chains | **`omni-action-video`** *(+ `gemini-omni-flash-api` for CLI flags)* | — | Paid video (`>360p` gated) |
| Speed-ramps, dead-hold trimming, `2 fps` labeled sheets, `120ms` digital-zero vacuums, `2f` stark flashes, `3–5f` hit-stops, decay shakes, sub-drops, VO ducking, dual `.srt`/`.ass` subs, seamless loops | **`sakuga-post-edl`** | **`sakuga-choreographer`** *(read-only EDL review)* | `$0` local |

*(For end-to-end story bibles, cast turnarounds, style shootouts, and cold-viewer audits across a full multi-scene short film, also pair with `ai-short-film-studio` if installed.)*

## 2. Recommended End-to-End DAG

```text
1. Style & Blueprint    -> fight-ekonte-director (Mode A: #1–#10 style, axis, camera inertia, tempo wave)
2. Ref & Plate Prep     -> pillow-edit-anchoring-fix (+ built-in NB3 $0 stills before any paid image CLI)
3. 3D Previs Block      -> action-3d-previs (saved .blend, grounded set, dominant arm FG, ray-locked moon)
4. Pre-Spend Gate       -> fight-ekonte-director (Mode B: MUST pass before spending paid image/video credits)
5. Motion / Video Gen   -> wan-vace-runpod (humanoid pose-lock) OR omni-action-video (giant/narrative/START+END)
6. Post-Gen Diff Audit  -> fight-ekonte-director (Mode C: 6-gate /10 diff -> $0 post-edit vs isolated re-roll)
7. Local $0 Finishing   -> sakuga-post-edl (speed-ramp EDL, flashes, hit-stops, vacuums, VO/subs, loop)
```

## 3. Config Separation (Keep Repo Skills Agnostic)

- **Committed project config (non-sensitive):** `.agents/config/project-production.json` — site watermark, repo slug, character voice IDs (`voice_<id>`), pronunciation locks, and video/subtitle defaults. Read before TTS, overlays, or subtitle exports.
- **Gitignored runtime/account state:** `.agents/local/runpod.local.json` (template: `.agents/config/runpod.local.example.json`) — pod IDs, cloud/account tier, budget cap, billing history. Never commit.
- **Secrets / API keys:** Environment variables only (`RUNPOD_API_KEY`, `GEMINI_API_KEY`). Never write keys to disk.

## 4. Hard Safety Gates (Always Enforce)

1. **Pre-spend approval:** Pause for explicit user confirmation before booting any paid RunPod GPU (show live stock, tier, `$/hr`), calling paid `gemini-api image` fallback (always try `$0` built-in image gen first), or rendering any Omni video **`>360p`**.
2. **Auto-terminate guard:** Every pod run requires explicit `--max-usd`; verify `active_pods: 0` immediately after pulling outputs.
3. **Never overwrite prior takes:** Save versioned files (`v1`, `v2`, `v3`, `v4`). Always inspect control clips, keyframes, and previs sheets visually before spending credits.
4. **No monolith drift:** When a stage fails, fix only that leaf node — never re-roll clean neighboring shots.

## 5. Benchmarks & Historical Knowledge Base

- **Consolidated benchmark ledger (`EXP-01..10`, `PV v1..v4`), `H1–H5` verdicts, 12 bug fixes, cost math, clip scouting, multi-character notes:** [references/knowledge-base.md](./references/knowledge-base.md)

## 6. Install (`skills.sh` & Antigravity Plugin)

```sh
# Individual skills (cross-platform)
npx skills add nogoo9/lore --skill anime-action-studio
npx skills add nogoo9/lore --skill fight-ekonte-director
npx skills add nogoo9/lore --skill action-3d-previs
npx skills add nogoo9/lore --skill wan-vace-runpod
npx skills add nogoo9/lore --skill omni-action-video
npx skills add nogoo9/lore --skill sakuga-post-edl

# Bundle all 6 skills + native subagents as one Antigravity plugin
bun run scripts/pack-anime-action-plugin.ts
```
