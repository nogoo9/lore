---
name: action-3d-previs
description: >-
  Zero-GPU 3D Blender multi-camera previs, scale-locking, and humanoid kick/flip
  biomechanics playbook for AI anime action. Use when blocking fight scenes in
  Blender, setting up 4-5 directional camera packs, locking extreme 4x-6x giant
  vs. human scale ratios, fixing backward Euler kick signs or floating boots,
  reviewing multi-shot stitching continuity, or exporting zero-GPU 3D sidecars
  before terminating a cloud GPU pod.
---

# Action 3D Previs (Zero-GPU Blocking & Scale Lock)

For multi-character, weapon, aerial, or mismatched-scale combat, block choreography **once** in a local `.blend` (`$0`) before painting keyframes or spending video credits.

## Core Reference

- **Multi-camera previs workflow, `4×–6×` scale locking, `180°` axis/weather rules, 16 verified anti-patterns, Cloud GPU Offload 3D checklist (`.bvh`/`.fbx`/`dwpose_keypoints.json`/masks), and Humanoid Kick Biomechanics & Multi-Angle 3D Hand-Blocking:** [references/multi-camera-previs-and-antipatterns.md](./references/multi-camera-previs-and-antipatterns.md)

## Quick Rules

1. **Ground every set element from `z = 0.0m`:** Continuous floor slab (`≥36–40m`), pillar plinths/arches, and remember centered unit cubes sit at `z - scale.z`. Hide debug scale bars outside layout checks.
2. **Color-code limbs asymmetrically:** `RIGHT = warm` (e.g., amber), `LEFT = cool` (e.g., cyan), sharp front-face marker — prevents depth swaps on `180°–360°` spins.
3. **Assert world-space kinematics after every keyframe pass:** Always call `bpy.context.view_layer.update()` before reading `matrix_world.translation`; log pelvis `(x, y, z)`, head-minus-pelvis vector, and planted `ankle_z` (`0.00–0.03m`).
4. **Keep the `.blend` forever:** Reuse exact physics for unlimited new close-in, OTS, and profile cuts at `$0`.
5. **Drop raw low-poly MP4s on close-up video renders:** Paint foot-anchored `START`/`END` stills over the 3D frames, then omit faceted proxy MP4s so cone snouts and polygon bracers never leak into 2D ink.

## Sibling Skills (By Name)

- Get shot angles, roll discipline, tempo, and Mode B `RE-BLOCK` audits from **`fight-ekonte-director`**.
- Render locked `START+END` stills via **`omni-action-video`** (or humanoid pose-locks via **`wan-vace-runpod`**).
- Use **`anime-action-studio`** for the full pipeline DAG.

## Install

```sh
npx skills add nogoo9/lore --skill action-3d-previs
```
