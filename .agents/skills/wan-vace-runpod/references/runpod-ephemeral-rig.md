# RunPod Ephemeral GPU Rig (`Wan 2.2 Fun VACE A14B` FP8)

Runpod is preferred for interactive R&D over Vast.ai (stopped instances still bill storage; P2P uptime varies) and Modal (great for scale-to-zero batch later, pricier for interactive R&D).

## 1. GPU Selection & Provider Baseline (Dec 2026)

| GPU | VRAM | RunPod Rate | Notes |
| --- | --- | --- | --- |
| **`NVIDIA A100-SXM4-80GB`** | `80 GB` | `$1.39/hr` Comm. / `$2.19/hr` Secure | **Recommended.** Holds both High+Low `14B` FP8 experts (`34.7 GB`) + `UMT5` (`6.7 GB`) + latents simultaneously with zero swapping. |
| `NVIDIA L40S` | `48 GB` | `$1.09/hr` Secure | Solid option when in stock (frequently out of stock globally). |
| `NVIDIA A40` | `48 GB` | `$0.59/hr` Secure | Best dollar value when `A100` is unavailable; slower than `A100`. |
| `NVIDIA RTX A6000` | `48 GB` | `$0.69/hr` Secure | Backup to `A40`. |
| `RTX 4090` | `24 GB` | `$0.60-$0.89/hr` | Avoid for dual `14B` Wan 2.2 (heavy RAM offloading). |

Always run `uv run scripts/vace_pipeline.py pod-status --output status.json` and confirm stock + `$/hr` with the user before creating a pod.

## 2. Boot Without `--template-id cw3nka7d08`

Passing `--template-id cw3nka7d08` returned bogus HTTP 400 `"no longer any instances available"` across 4 in-stock GPUs. Use the explicit image instead (boots `A100` in `~7s`):

- **Image:** `runpod/comfyui:1.3.3-comfyuiv0.30.0-cuda12.8`
- **Container disk:** `100 GB` (`ephemeral` = `$0` storage after `DELETE`)
- **Ports:** `8188/http`, `22/tcp`
- **Proxy URL:** `https://<POD_ID>-8188.proxy.runpod.net`

```sh
# Example REST API v2 body (use Python urllib on Windows PowerShell 5.1 to avoid quote stripping)
# POST https://api.runpod.io/v2/pods
# {
#   "name": "anime-vace-pod",
#   "image": "runpod/comfyui:1.3.3-comfyuiv0.30.0-cuda12.8",
#   "cloudType": "SECURE",
#   "gpu": {"id": "NVIDIA A100-SXM4-80GB", "count": 1},
#   "disk": 100,
#   "ports": ["8188/http", "22/tcp"]
# }
```

## 3. Verified `44.15 GB` Model Manifest (`Comfy-Org/Wan_2.2_ComfyUI_Repackaged`)

Do **not** bake a `44 GB` custom Docker image. `aria2c -x 16` over datacenter fiber pulls all 6 files in `~3 min` (`205-370 MiB/s`):

| Destination | Exact Filename | Size | Critical Note |
| --- | --- | ---: | --- |
| `models/diffusion_models/` | `wan2.2_fun_vace_high_noise_14B_fp8_scaled.safetensors` | `17.35 GB` | MoE high-noise pass |
| `models/diffusion_models/` | `wan2.2_fun_vace_low_noise_14B_fp8_scaled.safetensors` | `17.35 GB` | MoE low-noise pass |
| `models/text_encoders/` | `umt5_xxl_fp8_e4m3fn_scaled.safetensors` | `6.74 GB` | `CLIPLoader(type="wan")` |
| `models/vae/` | `wan_2.1_vae.safetensors` | `0.25 GB` | **14B uses `wan_2.1_vae`, NOT `wan2.2_vae`!** |
| `models/loras/` | `wan2.2_t2v_lightx2v_4steps_lora_v1.1_high_noise.safetensors` | `1.23 GB` | Fast drafts only (`4` steps, `cfg=1.0`) |
| `models/loras/` | `wan2.2_t2v_lightx2v_4steps_lora_v1.1_low_noise.safetensors` | `1.23 GB` | Fast drafts only (`4` steps, `cfg=1.0`) |

*(Optional future track: `wan2.2_animate_14B` `18.41 GB` in the same repo.)*

## 4. Custom Nodes (Only 2) & Bootstrap

Bypass `ComfyUI-Manager` V3.41 (it rejected custom HF URLs with `400` and git-clones with `500`). Upload and run `scripts/bootstrap_pod.sh` (LF line endings!) via SSH:

1. `Fannovel16/comfyui_controlnet_aux` (`OpenposePreprocessor` / `DWPreprocessor`)
2. `kijai/ComfyUI-DepthAnythingV2` (`DepthAnythingV2Preprocessor`)
3. Mandatory pip fixes: **`lazy_loader`** (skipped by `--no-deps`, crashes `open_pose/hand.py`) + **`onnxruntime-gpu`** + `huggingface_hub`.
4. Restart ComfyUI after fresh node install so `/object_info` registers them.

## 5. SSH Key Hot-Patch (Without Losing the GPU)

If SSH returns `Permission denied` because your RunPod account still holds an older public key:
1. Send `PATCH https://api.runpod.io/v2/pods/{POD_ID}` appending your local `~/.ssh/id_ed25519.pub` into `env` (`PUBLIC_KEY`).
2. Restart the pod in place — keeps the locked `A100`.
3. Never use `runpodctl pod update --env` in Windows PowerShell 5.1 (quote stripping corrupts JSON).

## 6. Teardown & Rate-Limit Rules

- **Always `DELETE` (terminate), never merely stop**, so ephemeral disk and compute return straight to `$0/hr`.
- Verify with `uv run scripts/vace_pipeline.py pod-terminate --pod-id <POD_ID> --output term.json` and confirm `"active_pods": 0`.
- **Rate limits (`docs.runpod.io`):** REST API v2 enforces minute, hour, and day windows with `HTTP 429` + `Retry-After`. `vace_pipeline.py` enforces a cross-process monotonic `1.0` req/s lock + exponential backoff with jitter on `5xx`.
- **Pre-flight CLI check:** `runpodctl 3.2.0-73f2d2f` (`SHA-256` verified) works nicely for inspection; `RUNPOD_API_KEY` stays strictly in User/Process env (never printed or saved).
