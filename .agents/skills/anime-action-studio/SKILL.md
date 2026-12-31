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

## 2. Canonical 10-Stage AI Anime & Fight Production Pipeline

Mirrors traditional anime production (*Settei → e-konte → Layout → Genga → Leica Reel → Douga → Satsuei*), re-ordered so **every expensive error gets caught at `$0` before touching paid video credits**:

| Stage | Traditional Equivalent | Owner Skill / Agent | Deliverable & Hard Exit Gate | Cost |
| --- | --- | --- | --- | --- |
| **1. Story & Move Inventory** | *Kyakuhon* (Script) | User / `ai-short-film-studio` | Scene conflict, canon move/quirk list, opponent move archetypes, and turn outcomes. | `$0` |
| **2. Character & Arena Lock** | *Settei* (Design Sheets) | `pillow-edit-anchoring-fix` (+ built-in NB3) | Clean **low-accessory combat turnarounds**, fixed armor/prop chirality, **2-Row Action-Move FX Sheets** (see §2A), arena geometry, and **matched render finish** (`2D cel` vs `3D CG` — no accidental mix!). | `$0` |
| **3. *e-konte* Blueprint** | *e-konte* (Storyboard) | **`fight-ekonte-director` (`Mode A`)** / `fight-ekonte-artist` | Shot-by-shot cut list: style `#1–#11`, `180°`-safe axis, 7-shot rotation, `≥2` axes changed per cut, `Hold`/`Burst` purity, `max/min ≥ 2.5×`, `0.5–1.2s` seam-hiding inserts, SFX/vacuum cues. | `$0` |
| **4. 3D Previs / Layout** *(2-shots)* | *Layout* | **`action-3d-previs`** | Saved `.blend` locking world scale, reach, ground contact (`min_z=0.00m`), compass-locked key/moon, and **0** arm-overlap rear-flank errors. Run **`fight-ekonte-director` (`Mode B`)** before painting. | `$0` |
| **5. Shot Keyframes + Wireframe QA** | *Genga* (Key Art) | Built-in NB3 + `pillow-edit-anchoring-fix` | One **composite locked-scale `START` (+ settled `END`)** per multi-char cut + standalone solo/surface inserts. Fix hands/weapons **here**, never in video! **Gate:** verify every 2-shot with **neon-cyan 3D edge wireframes + UV boxes** (`Boot y%`, `Ratio`). | `$0` |
| **6. Timed Animatic (*Leica Reel*)** | *Video Board / Leica Reel* | **`sakuga-post-edl`** (local FFmpeg/PIL) | `$0` MP4 cutting Stage-5 stills at **exact target frame counts** with simple Ken-Burns moves, temp SFX, silence vacuums, flashes, and burned-in Shot IDs/timecodes. **Gate:** approve pacing & shot contrast *before* video spend! | `$0` |
| **7. Low-Res Motion Drafts** | *Rough Douga* | **`wan-vace-runpod`** *(humanoid pose-lock)* or **`omni-action-video`** *(`360p`/`480p`)* | Cheap draft clips proving trajectory, mass, living *tame*, and clean silhouettes (omit raw low-poly 3D MP4s on locked `START+END` pairs). | Low `$` |
| **8. Post-Gen Diff & Isolated Re-Roll** | *Sakkan* (Animation Check) | **`fight-ekonte-director` (`Mode C`)** | `2 fps` labeled sheets + `6`-gate `/10` scores splitting **`POST-EDIT ($0)`** from **`RE-ROLL (single shot only)`**. Never re-roll clean neighbors! | `$0` |
| **9. Final High-Res Renders** | *Clean Douga / Paint* | **`omni-action-video`** (`720p`/`1080p`) / `wan-vace-runpod` `20-step` | **Explicit pre-spend OK first!** Render **fresh Gen-1 clips** directly from locked Stage-5 plates (**never daisy-chain `clip N → clip N+1`** — causes halo/sharpening decay!). | Paid `$` |
| **10. Compositing, Audio & Mix** | *Satsuei* (Finish) | **`sakuga-post-edl`** / `sakuga-choreographer` | Speed-ramps (or crisp `1.00×` + `3–5f` hit-stops / stepped `12fps` option), `2f` flashes, decay shakes, `120–160ms` vacuums, `36 Hz` sub-drops, unified grade/particles, Foley/score/dual-audio `.srt`, seamless loop or `5s` YouTube dark tail. | `$0` |

> **Fast-fail rule:** If a fight feels flat or confusing, fix it at **Stage 3 (`e-konte`)** or **Stage 6 (Animatic)** — never burn Stage-9 renders trying to rescue bad shot variety, timing, or choreography.

### 2A. Standard Layout for Action-Move Concept Art (`2-Row` Neutral-Slate Sheet)

Use a **`16:9` two-row layout** on a **matte neutral mid-dark slate grey background (`~#464D58`)** whenever designing signature move concept sheets (so both dark costumes **and** bright white-gold/energy FX pop cleanly — never pale parchment for glowing/whiteout moves, and never jam wide action FX into tight 4-column strips):

- **Top Row (`~56%` height) — Clean `4`-View Riggable Peak-Silhouette Turnaround:** `FRONT`, `3/4 ACTION`, `SIDE PROFILE`, and `BACK` sharing **the exact same single frozen 3D pose** on horizontal ground/knee/hip/waist/shoulder/head datum lines — **capture the move's single most dramatic peak silhouette** (falling back to post-fire/release only when massive FX would bury the joints, as in delayed-detonation domes). Watch vertical height budgets so raised arms/props never compress character proportions: angle diagonal ~`40–45°` or widen the stance rather than squishing the body. Keep joints clear of giant rings or flares (hairline trails/wisps only) and lock exact weapon/prop handedness and active limb chirality across all `4` views.
- **Bottom Row (`~34%` height) — `3`-Beat FX Timing Strip:** Three equal side-view panels separated by thin borders showing the move's temporal arc and spatial gap (e.g., *Beat 1: Initiation / Trigger* → *Beat 2: Hang / Compression / Dead-Silence Beat* → *Beat 3: Peak Release / Detached Impact Dome*, with scale/rim-light/wind reaction clearly readable).
- **Resolution workflow:** Draft and lock layout at `$0` built-in (`1344×756`), then promote approved masters to true **`2K` (`2720×1530` PNG)** via Gemini web app or approved `gemini-api image --image-size 2K`.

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
