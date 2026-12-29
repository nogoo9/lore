#!/usr/bin/env bash
set -euo pipefail

# Idempotent RunPod bootstrap for Wan 2.2 Fun VACE A14B (FP8) + LightX2V + OpenPose/DWPose + DepthAnythingV2.
# Verified Comfy-Org/Wan_2.2_ComfyUI_Repackaged manifest (~44.15 GB).
# Pulls directly from Hugging Face via aria2c -x 16 (~3 min on datacenter fiber).

echo "=== [1/5] Locate ComfyUI root ==="
COMFY=""
for d in /workspace/runpod-slim/ComfyUI /workspace/ComfyUI /ComfyUI /app/ComfyUI; do
  if [ -f "$d/main.py" ]; then COMFY="$d"; break; fi
done
if [ -z "$COMFY" ]; then
  echo "ERROR: Could not find ComfyUI main.py" >&2
  exit 1
fi
echo "COMFY=$COMFY"
cd "$COMFY"

echo "=== [2/5] Install aria2 and ffmpeg if missing ==="
if ! command -v aria2c >/dev/null 2>&1 || ! command -v ffmpeg >/dev/null 2>&1; then
  apt-get update -qq && DEBIAN_FRONTEND=noninteractive apt-get install -y -qq aria2 ffmpeg >/dev/null
fi

echo "=== [3/5] Install minimal custom nodes (OpenPose/DWPose + DepthAnythingV2) ==="
mkdir -p "$COMFY/custom_nodes"
cd "$COMFY/custom_nodes"
install_node() {
  local repo="$1" dir="$2"
  if [ ! -d "$dir" ]; then
    git clone --depth 1 "$repo" "$dir"
    if [ -f "$dir/requirements.txt" ]; then
      python3 -m pip install -q --no-deps -r "$dir/requirements.txt" 2>/dev/null || python3 -m pip install -q -r "$dir/requirements.txt"
    fi
  else
    echo "  already present: $dir"
  fi
}
install_node "https://github.com/Fannovel16/comfyui_controlnet_aux.git" "comfyui_controlnet_aux"
install_node "https://github.com/kijai/ComfyUI-DepthAnythingV2.git" "ComfyUI-DepthAnythingV2"
# lazy_loader is skipped by --no-deps and breaks skimage inside comfyui_controlnet_aux/open_pose/hand.py
python3 -m pip install -q lazy_loader onnxruntime-gpu huggingface_hub || true

echo "=== [4/5] Download verified Wan 2.2 Fun VACE FP8 stack (~44.15 GB) ==="
BASE="https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/resolve/main/split_files"
mkdir -p "$COMFY/models/diffusion_models" "$COMFY/models/text_encoders" "$COMFY/models/vae" "$COMFY/models/loras" "$COMFY/input" "$COMFY/output"

dl() {
  local url="$1" dir="$2" out="$3"
  if [ -s "$dir/$out" ]; then
    echo "  SKIP (exists): $out ($(du -h "$dir/$out" | cut -f1))"
  else
    echo "  GET: $out"
    aria2c -x 16 -s 16 -k 1M -c --console-log-level=warn --summary-interval=10 -d "$dir" -o "$out" "$url"
  fi
}

dl "$BASE/diffusion_models/wan2.2_fun_vace_high_noise_14B_fp8_scaled.safetensors" "$COMFY/models/diffusion_models" "wan2.2_fun_vace_high_noise_14B_fp8_scaled.safetensors"
dl "$BASE/diffusion_models/wan2.2_fun_vace_low_noise_14B_fp8_scaled.safetensors"  "$COMFY/models/diffusion_models" "wan2.2_fun_vace_low_noise_14B_fp8_scaled.safetensors"
dl "$BASE/text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors"                   "$COMFY/models/text_encoders"    "umt5_xxl_fp8_e4m3fn_scaled.safetensors"
dl "$BASE/vae/wan_2.1_vae.safetensors"                                            "$COMFY/models/vae"              "wan_2.1_vae.safetensors"
dl "$BASE/loras/wan2.2_t2v_lightx2v_4steps_lora_v1.1_high_noise.safetensors"      "$COMFY/models/loras"            "wan2.2_t2v_lightx2v_4steps_lora_v1.1_high_noise.safetensors"
dl "$BASE/loras/wan2.2_t2v_lightx2v_4steps_lora_v1.1_low_noise.safetensors"       "$COMFY/models/loras"            "wan2.2_t2v_lightx2v_4steps_lora_v1.1_low_noise.safetensors"

echo "=== [5/5] Disk & ComfyUI summary ==="
df -h "$COMFY" | tail -n 1
ls -lh "$COMFY/models/diffusion_models" "$COMFY/models/text_encoders" "$COMFY/models/vae" "$COMFY/models/loras"
echo "BOOTSTRAP_DONE=1"
echo "NOTE: Restart ComfyUI after fresh custom-node install so /object_info registers all nodes."
