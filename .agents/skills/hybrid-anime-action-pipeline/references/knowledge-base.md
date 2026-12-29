# Consolidated Knowledge Base — Hybrid Anime Action Pipeline

Complete record distilled from *Blood Moon Causeway* (`Monday v9`, `POD-01`, `EXP-00..10`, and `PV v1..v4`, December 2026). Every metric, bug, cost, and verdict reflects verified local/cloud runs.

---

## 1. Strategic Architecture Decisions

### Why Not ComfyUI for Everything?
- Local **`RTX 4060` (`8 GB` VRAM)** handles `DWPose` (`~350 MB`), `SD 1.5` + AnimateDiff, and `Wan VACE 1.3B` GGUF (`480p` w/ `32 GB+` RAM). It hits a wall on `Wan 14B` (PCIe RAM offloading: `10-20+ min`/clip).
- Rebuilding everything inside ComfyUI throws away zero-LoRA multi-view consistency (Nano Banana 3) and native `48 kHz` audio (Omni 1.2 Flash).
- **Decision:** Hybrid pipeline. Use ComfyUI visual node graphs only during R&D; once a workflow wins, export the API JSON (`assets/*.api.json`) and run headlessly beside `gemini-api` and `ffmpeg`.

### Why Not Omni Alone or Hand-Drawn Stick Figures?
- **Omni `--video-reference` (`R2V`)** reads motion semantically: multi-beat combos in `3s` get approximated, dropped, or flipped.
- **Primitive stick/greybox R2V** risks *R2V Blob Poisoning* (rubbery joints or flat proportions leaking into final pixels).
- **Omni `--video` (`V2V`)** locks frame timing, **but** leaks the source clip's brushwork, proportions, and anatomy (seen when `17_t42` leaked *Mononoke* soft shading, round cat proportions, and missing glasses).
- **Human-vs-Nonhuman Routing:** `DWPose`/`OpenPose` is trained on human anatomy. Exclude quadrupeds (`Horlicks`), tiny floating familiars (`Kopi`), and colossal monsters (`9m` `Rat Ogre`) from DWPose; route them to Omni `I2V` / 2-frame `Start+End`.

### Proven 5-Stage End-to-End Flow
1. **Stage A (Prep, `$0`):** Locked 2K model sheet -> crop 1 panel -> BFS flood-clean to solid `#292B37` (zero text/grid lines). Pick clean solo bright-backdrop control clip, crop foreground distractors, ramp `1.4x`, strip audio (`-an`), scale `832x480`, `4n+1` frames (`81f` @ `24 fps`).
2. **Stage B (VACE, `~$0.05` draft / `~$0.29` final):** Ephemeral RunPod `A100-SXM4-80GB` pulls `44.15 GB` native `Wan 2.2 Fun VACE A14B` FP8 via `aria2c -x 16` (`~3 min`). Extract body-only `OpenPose` -> draft 4-step `LightX2V` -> finalize 20-step `cfg=3.5` (no LoRA).
3. **Stage C (Omni Polish, `1` `720p` call):** Trim winning VACE clip to exact integer `3.000s` (`72f` @ `24 fps`, `-an`). Pass straight to Omni 1.2 Flash V2V (`720p`) with painted gothic BG plate + character sheet ref + lateral tracking pan prompt + native `48 kHz` SFX. Terminate pod immediately!
4. **Stage D (Long Loop, optional `3` calls):** Chain `3` `--extend` turns (`+10s`, `+10s`, `+7s`) via `--previous-interaction-id` up to Omni's exact **`30.0s` cap** (`720f`).
5. **Stage E (Post, `$0` local):** Cut dead holds, add `3` *sakuga* brakes (`0.78x-0.82x`), `120ms` digital-zero vacuum, `2f` stark flash, `3f` hit-stop, `0.50s` AV crossfade seam, minimal lower-third PV titles, ducked custom-voice VO, and dual `.srt`/`.ass` export.

---

## 2. Hypotheses & Empirical Verdicts

| ID | Hypothesis | Result | Evidence |
| --- | --- | --- | --- |
| **H1** | Thin hand-drawn stick figures break `DWPose` keypoint detection. | **Confirmed (avoided)** | Chose real bright-backdrop martial arts (`Pexels 7045154`). Even real footage dropped the sky-high axe-kick leg in `OpenposePreprocessor`, showing why thin sketches fail harder. |
| **H2** | Real clip -> `OpenPose` / `Depth` locks `Monday v9` style and pose. | **Split verdict** | **`OpenPose`: YES** (`4.8-5/5` ID, `3.5-4/5` motion). **`Depth` (mismatched male->female): NO** (`1/5` ID at 4-step, `3/5` at 20-step). |
| **H3** | `Depth` avoids limb flips better than `OpenPose` on fast kicks. | **True for motion, fatal for mismatched ID** | `Depth` (pillar-free) scored `5/5` motion on all kicks & `360°` spin, **but** required cropping a `30px` foreground white pillar that hijacked depth normalization. |
| **H4** | Local *sakuga* post-edit (`speed-ramp`, `2f` flash, `3f` hit-stop, `120ms` vacuum) pushes action to theatrical anime velocity. | **Confirmed** | Turning raw `30.0s` `EXP-10` into `20.42s` `EXP-10_SAKUGA_SPEEDRAMP_LOOP_720p.mp4` eliminated 5 dead/floaty holds and locked the slam drop cleanly onto the score drop (`00:25.00`). |
| **H5** | Hybrid `Wan VACE -> Omni V2V` beats either tool alone. | **Confirmed** | `EXP-04` locked *DBZ* kick timing & `Monday v9` hat/silhouette; `EXP-07b` added razor glasses, rose-window courtyard, tracking parallax, shockwave VFX, and `48 kHz` SFX in `84s`. |

---

## 3. Complete Experiment Ledger (`POD-01` + Omni + Local PV)

### Cloud VACE Runs (`A100-SXM4-80GB` Secure, `$2.19/hr`, `832x480`, `81f @ 24 fps`, `monday_v9_3q_action_ref.png`)
| Run | Control | Steps / LoRA | Seed | Time | Est. `$` | Motion | ID | Key Finding / Verdict |
| --- | --- | --- | --- | ---: | ---: | :---: | :---: | --- |
| `controls` | `nopillar_81f` | Pose + Depth | — | `200.1s` | `$0.122` | — | — | Body-only Pose + pillar-free `DepthAnythingV2` (`10/10` depth). |
| `EXP-01` | `OpenPose` | `4` (`LightX2V`) | `4201` | `102.6s` | `$0.062` | `3.5/5` | `5/5` | Exact hat+`M`, glasses, bob, plaid, armillary, thigh-highs. Slight cloak smear; `360°` spin stayed front-facing. |
| `EXP-02` | `Depth` | `4` (`LightX2V`) | `4201` | `88.7s` | `$0.054` | `5/5` | `1/5` | **Diagnostic gold:** Male 3D volume erased hat/glasses/bob; kept studio potted plant! Never V2V. |
| `EXP-03` | `Depth` | `20` (none, `cfg 3.5`) | `4201` | `472.3s` | `$0.287` | `5/5` | `3/5` | Slate-blue *Castlevania* mood + recovered glasses/face/bob; hat brim still clipped by male head volume. |
| **`EXP-04`** | **`OpenPose`** | **`20` (none, `cfg 3.5`)** | **`4201`** | **`472.7s`** | **`$0.288`** | **`4/5`** | **`4.8/5`** | **ComfyUI WINNER.** Zero cloak smear, crisp ink & mist, full hat+`M`. Trimmed `0.20-3.20s` -> `EXP-04_trim_3s_72f.mp4`. |
| `EXP-05` | `OpenPose` | `4` (`LightX2V` `0.80`) | `7777` | `84.3s` | `$0.051` | `3.5/5` | `5/5` | Crispest glasses + magenta punch trail; cloak smear remained from `LightX2V`. Great seed-scout config. |

### Omni 1.2 Flash Polish & `30s` Extension Chain (`$0` RunPod)
| Run | Input | Res / Dur | Time | Motion | ID | Key Finding / Verdict |
| --- | --- | --- | ---: | :---: | :---: | --- |
| `EXP-06` | `EXP-04_trim_3s_72f` -> Omni V2V | `360p` / `3s` | `52s` | `4.5/5` | `5/5` | Crisp glasses + magenta arc + `48 kHz` SFX; flat brick BG; `0.0-0.6s` stance hold. |
| `EXP-07a` | `EXP-06` -> Omni V2V + BG plate + pan | `720p` / `3s` | `86s` | `4/5` | `5/5` | Pure SFX (zero music), gorgeous cathedral; inherited `EXP-06`'s `0.6s` hold. |
| **`EXP-07b`** | **`EXP-04_trim_3s_72f` -> Omni V2V + BG plate + pan** | **`720p` / `3s`** | **`84s`** | **`5/5`** | **`5/5`** | **3s Base WINNER.** Zero frozen intro, real tracking pan/parallax, magenta shockwave ring slam. (Tiny duplicate collar `M` at `1.33s`.) |
| `EXP-08` | `EXP-07b` `--extend` `+10s` | `720p` / `13.0s` | `80s` | `5/5` | `5/5` | Rebound sparks, double crescent kicks, inverted backflip across rose window, 3-pt landing. |
| `EXP-09` | `EXP-08` `--extend` `+10s` | `720p` / `23.0s` | `113s` | `5/5` | `5/5` | Zero collar `M` bug! Orbiting camera, tornado roundhouse w/ petals, crater-shattering drop slam. |
| **`EXP-10`** | **`EXP-09` `--extend` `+7s` (Omni max)** | **`720p` / `30.0s`** | **`146s`** | **`5/5`** | **`5/5`** | **Full 30s Loop Master.** Final crescent wand-slash + slide back onto right-center flagstones (`x≈74%`) mirroring `00:00.0`. Loop: `29.45s` (`0.55s` seam). |

### Local `$0` Post-Edit & Character Intro PV Iterations (`1280x720`, `24 fps` CFR, `20.42s`)
| Artifact | Size | Status | What We Learned |
| --- | ---: | --- | --- |
| `ULTIMATE_SHOWCASE_4STAGE_720p.mp4` | `1.73 MB` | Hero blog embed | `Source | OpenPose | EXP-04 | EXP-07b` + real `48 kHz` audio. |
| `EXP-10_SAKUGA_SPEEDRAMP_LOOP_720p.mp4` | `15.82 MB` | Text-free master | Trims 5 dead holds, 3 brakes, `120ms` vacuum + `2f` flash + `3f` hit-stop @ `14.04s`, `0.50s` seam. |
| `MONDAY_CHARACTER_INTRO_PV_720p.mp4` (`v1`) | `15.74 MB` | Backup | Clean minimal layout, `T27_M3` drop `@14.04s`; pre-canon `BRAWLER-WITCH` text, no VO. |
| `MONDAY_CHARACTER_INTRO_PV_v2_720p.mp4` (`v2`) | `15.60 MB` | Archived | Added 2 floating *Daylight Witch* dossier cards w/ portrait thumb. **Cut by user: too distracting over fight choreography.** |
| `MONDAY_CHARACTER_INTRO_PV_v3_720p.mp4` (`v3`) | `15.69 MB` | Backup | Clean `v1` layout + canon `THE DAYLIGHT WITCH` + longer lower-third + **Option B VO** (custom prompted voice) w/ ducking. Nit: pale arch behind `0:06` epigraph. |
| **`MONDAY_CHARACTER_INTRO_PV_v4_720p.mp4` (`v4`)** | `15.69 MB` | **FINAL CLEAN** | Fixed `0:06` epigraph contrast with feathered dark backing gradient (invisible box edge). |
| **`MONDAY_CHARACTER_INTRO_PV_v4_softsub_720p.mp4`** | `15.69 MB` | **FINAL WEB** | Lossless `eng` `mov_text` soft-sub + matching `MONDAY_CHARACTER_INTRO_PV_v4_720p.srt`. |
| **`MONDAY_CHARACTER_INTRO_PV_v4_hardsub_720p.mp4`** | `15.18 MB` | **FINAL SOCIAL** | Styled `Palatino Linotype` ivory `.ass` burned-in (`-c:a copy`), zero overlap across all 5 cues. |

---

## 4. Exact Cost Ledger (`POD-01`)

| Item | Usage | Exact Cost |
| --- | --- | ---: |
| RunPod `A100-SXM4-80GB` Secure (ephemeral pod, `$2.19/hr`, `100 GB` disk) | `~51 min` (`$1.9091` GPU + `$0.0116` disk, live `/v2/billing`) | **`$1.92`** |
| Built-in NB3 + Pillow + `ffmpeg` + `sakuga` + PV `v1-v4` + SRT/ASS | Local / built-in | `$0.00` |
| Paid `gemini-api image` (`2K` courtyard BG plate after 2x free `503`) | `1` image | API quota |
| Gemini Omni 1.2 Flash (`EXP-06` `360p`, `EXP-07a/b`, `EXP-08..10` `720p`) | `6` calls | API quota |
| `gemini-3.8-flash-tts` (`vo_b1`, `vo_b2`, `vo_b3`, custom prompted voice) | `3` short clips | API quota |
| **Post-teardown RunPod burn** | Verified `ACTIVE PODS: 0` | **`$0.00/hr`** |

*(Hard cap was `$10.00`; settled `$1.92`, leaving `$8.08` unused. An earlier mid-session balance snapshot read `$1.80` before the final billing bucket settled.)*

---

## 5. Twelve Verified Bugs & Fixes

1. **RunPod `--template-id cw3nka7d08` false out-of-stock HTTP 400** across 4 in-stock GPUs -> pass `--image runpod/comfyui:1.3.3-comfyuiv0.30.0-cuda12.8 --container-disk-in-gb 100` (booted `A100` in `7s`).
2. **Stale account SSH key (`Permission denied`)** -> hot-patch live via `PATCH https://api.runpod.io/v2/pods/{id}` appending `id_ed25519.pub` + restart without losing the locked GPU.
3. **PowerShell 5.1 quote stripping on `runpodctl pod update --env`** -> send JSON via Python `urllib` instead of shell-escaped strings.
4. **`ComfyUI-Manager` V3.41 rejected custom HF URLs (`400`) & git-clone (`500`)** -> SSH + `scripts/bootstrap_pod.sh`.
5. **`pip install --no-deps` broke `OpenposePreprocessor`** (`ModuleNotFoundError: lazy_loader`) -> explicitly install `lazy_loader` + `onnxruntime-gpu`.
6. **Hand/face pose detection burned `213s` on `81f`** -> set `detect_hand="disable"` and `detect_face="disable"` (body-only).
7. **`SaveVideo` odd-width `libx264` crash (`887x512`)** from `DepthAnythingV2Preprocessor(resolution=512)` -> always chain `ImageScale(832, 480)` before `SaveVideo`.
8. **`30px` white foreground pillar hijacked `Depth Anything V2` normalization** (fighter crushed to `#282828` on half of clip) -> crop `80px` off right edge (`crop=1280:738:0:170`), yielding `10/10` depth across `81/81` frames.
9. **`OpenposePreprocessor` dropped the sky-high axe-kick leg (`00:01.33`) and flipped knee (`00:02.67`)** -> `Wan 2.2 Fun VACE` still inferred the missing kick cleanly from neighboring frames.
10. **Wikimedia `429` + `ffmpeg` TLS chunk drop on `Charge`** -> use `video.blender.org` API / Windows `curl.exe` (`SChannel`) / Pexels studio clips.
11. **`browser` subagent left on `Model: "inherit"` ran `548` steps (~23 min)** -> always invoke `browser` subagents with `Model: "flash"`.
12. **Subtle `atempo` zip on sped-up crackles (`0:04-0:12`)** -> acceptable under driving guitar/VO; swap for a `1.00x` wind bed on dialogue-led edits if noticeable.

---

## 6. Control-Clip Scouting Notes (Copyright-Safe)

| Clip | License / Source | Verdict |
| --- | --- | --- |
| **`Pexels 7045154`** (*RDNE Stock project*) | Royalty-free Pexels | **PRIMARY WINNER.** Solo full-body duck-dodge -> axe kick -> crescent -> `360°` spin kick vs bright windows (`09.50-14.22s`, `1.40x`, `crop=1280:738:0:170`). |
| `Pexels 6005335` (*olia danilevich*) | Royalty-free Pexels | Great staged 2-fighter female taekwondo test on pure `#FFFFFF` cyclorama (`00.60-05.20s`, `1.50x`). |
| *Sintel* (`00:48.95-00:52.32`) | `CC-BY 3.0` Blender Foundation | Clean snow dodge/parry/wrist-lock (`81f`/`49f` staged); grounded weapon combat, not *DBZ* speed. |
| *HERO*, *Agent 327*, *Charge* | `CC-BY 4.0` Blender Foundation | Skipped: jetpack/dialogue, slapstick TLS drop, or dark backlit cuts every `~1s`. |
| `Pexels 32055676`, `7780192` | Royalty-free Pexels | Skipped: gym crowd pollutes `DWPose`, or static standoff. |

Best future source strategy: **(1) Mixamo free mocap** (`Hurricane Kick`, `Aerial Evade`, `Combo Punch`) flat-lit with orbiting camera, **(2) bright studio Pexels tricking/taekwondo** ramped `1.4x-2.1x`, or **(3) private `3s` anime clip** (publishing only abstract `OpenPose`/`Depth` maps).

---

## 7. Future `POD-02` Roadmap (Unrun Ideas)

- **Matched-silhouette `Depth` test:** Run staged `pexels_6005335_duel_49f_16fps.mp4` (female fighters, pure `#FFFFFF`) to confirm whether `Depth` preserves `Monday v9` when body volume matches.
- **Character-replacement track:** Benchmark `wan2.2_animate_14B` (`18.41 GB` in `Comfy-Org/Wan_2.2_ComfyUI_Repackaged`) against `Wan 2.2 Fun VACE` `EXP-04`.
- **Two-pass VO polish:** Replace `atempo`-sped background ambience under dialogue with a clean `1.00x` stereo wind bed.
- **Blog export:** Copy `blog_hybrid_wan_vace_omni.md` + `ULTIMATE_SHOWCASE_4STAGE_720p.mp4` + `COMPARE_SRC_vs_EXP01_vs_EXP02.mp4` + `COMPARE_2x2_VACE_EXP01_02_03_04.mp4` + `PV v4` into `lore/apps/web/src/content/blog/` (follow `lore/.agents/rules/content-and-voice.md` & R2 upload rules).
