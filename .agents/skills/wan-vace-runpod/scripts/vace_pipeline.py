#!/usr/bin/env python3
"""Headless CLI for the Hybrid Anime Action Pipeline (stdlib-only, run with `uv run`).

Manages ephemeral RunPod REST API v2 checks/teardown, local FFmpeg prep/trims/loops,
and ComfyUI Wan 2.2 Fun VACE A14B FP8 control extraction & generation with:
- Cross-process monotonic rate limiting (default 1.0 req/s for RunPod REST API v2)
- Dedicated RateLimitError on HTTP 429 (honors Retry-After header)
- Exponential backoff with jitter on 5xx errors
- Full response bodies surfaced on non-retriable 4xx errors
- Mandatory --output <json> file output on every subcommand
- Mandatory --max-usd auto-terminate safety guard on pod runs
"""
from __future__ import annotations

import argparse
import json
import mimetypes
import os
from pathlib import Path
import random
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid

RUNPOD_API_BASE = "https://api.runpod.io/v2"
RUNPOD_MIN_INTERVAL_S = 1.0  # Official docs cite min/hr/day windows; default 1 req/s.
LOCK_PATH = Path.home() / ".cache" / "hybrid_anime_action.lock"
USER_AGENT = "HybridAnimeActionPipeline/1.0"

DEFAULT_NEG_PROMPT = (
    "blurry, soft watercolor, Miyazaki, Studio Ghibli, pastel haze, chibi, 3D CGI, "
    "photorealistic, text, watermark, model sheet grid, multiple panels, labels, "
    "subtitles, bad anatomy, extra limbs, extra fingers, fused fingers, deformed face, "
    "static frame, slow motion, cluttered crowd, flickering, low quality, jpeg artifacts"
)


class RateLimitError(RuntimeError):
    """Raised when an upstream API responds with HTTP 429 Too Many Requests."""


def _eprint(msg: str) -> None:
    print(msg, file=sys.stderr, flush=True)


def _write_json(path: str, payload: dict) -> None:
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2)
    print(f"Success! Data written to: {out}")


def _run_cmd(cmd: list[str]) -> str:
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"Command failed ({' '.join(cmd[:6])}):\n{proc.stderr[-800:]}")
    return proc.stdout.strip()


def _get_runpod_key() -> str:
    # Read from process env first; on Windows fall back to User env without printing it.
    key = os.environ.get("RUNPOD_API_KEY", "").strip()
    if not key and sys.platform == "win32":
        try:
            proc = subprocess.run(
                ["powershell", "-NoProfile", "-Command",
                 "[Environment]::GetEnvironmentVariable('RUNPOD_API_KEY','User')"],
                capture_output=True, text=True, timeout=10,
            )
            key = proc.stdout.strip()
        except Exception:
            key = ""
    if not key:
        raise RuntimeError("RUNPOD_API_KEY is not set in Process or User environment.")
    return key


class MonotonicRateLimiter:
    """Cross-process-safe rate limiter backed by a shared lock/timestamp file."""

    def __init__(self, lock_path: Path, min_interval_s: float = RUNPOD_MIN_INTERVAL_S):
        self.lock_path = lock_path
        self.min_interval_s = min_interval_s
        self._last_mono = 0.0

    def wait(self) -> None:
        self.lock_path.parent.mkdir(parents=True, exist_ok=True)
        # In-process monotonic guard first
        now_m = time.monotonic()
        rem = self.min_interval_s - (now_m - self._last_mono)
        if rem > 0 and self._last_mono > 0:
            time.sleep(rem)
        # Cross-process advisory stamp (portable on Windows + POSIX)
        for _ in range(20):
            try:
                last_wall = float(self.lock_path.read_text(encoding="utf-8").strip())
            except Exception:
                last_wall = 0.0
            delta = time.time() - last_wall
            if 0 <= delta < self.min_interval_s:
                time.sleep(self.min_interval_s - delta)
                continue
            try:
                self.lock_path.write_text(f"{time.time():.6f}", encoding="utf-8")
            except Exception:
                pass
            break
        self._last_mono = time.monotonic()


def _http_request(
    url: str,
    *,
    method: str = "GET",
    headers: dict[str, str] | None = None,
    data: bytes | None = None,
    timeout: int = 60,
    limiter: MonotonicRateLimiter | None = None,
    max_retries: int = 3,
) -> bytes:
    hdrs = {"User-Agent": USER_AGENT}
    if headers:
        hdrs.update(headers)
    for attempt in range(max_retries + 1):
        if limiter is not None:
            limiter.wait()
        req = urllib.request.Request(url, data=data, headers=hdrs, method=method)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except urllib.error.HTTPError as exc:
            body_text = ""
            try:
                body_text = exc.read().decode("utf-8", errors="replace")
            except Exception:
                body_text = "<unreadable body>"
            if exc.code == 429:
                retry_after = exc.headers.get("Retry-After", "unknown")
                raise RateLimitError(
                    f"HTTP 429 rate-limited on {url} (limit ~{RUNPOD_MIN_INTERVAL_S:.1f}s/req, "
                    f"Retry-After={retry_after}). Body: {body_text[:600]}"
                ) from exc
            if 500 <= exc.code < 600 and attempt < max_retries:
                backoff = (2 ** attempt) + random.uniform(0.1, 0.5)
                _eprint(f"[retry {attempt + 1}/{max_retries}] HTTP {exc.code} on {url}; sleeping {backoff:.2f}s")
                time.sleep(backoff)
                continue
            raise RuntimeError(
                f"HTTP {exc.code} on {method} {url}: {body_text[:1000]}"
            ) from exc
        except urllib.error.URLError as exc:
            if attempt < max_retries:
                backoff = (2 ** attempt) + random.uniform(0.1, 0.5)
                _eprint(f"[retry {attempt + 1}/{max_retries}] URLError on {url}: {exc}; sleeping {backoff:.2f}s")
                time.sleep(backoff)
                continue
            raise RuntimeError(f"Network error on {method} {url}: {exc}") from exc
    raise RuntimeError(f"Exhausted retries for {url}")


def _runpod_api(method: str, path: str, body: dict | None = None, timeout: int = 30) -> dict | list | None:
    limiter = MonotonicRateLimiter(LOCK_PATH, RUNPOD_MIN_INTERVAL_S)
    key = _get_runpod_key()
    headers = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}
    raw_body = json.dumps(body).encode("utf-8") if body is not None else None
    raw = _http_request(
        f"{RUNPOD_API_BASE}{path}",
        method=method,
        headers=headers,
        data=raw_body,
        timeout=timeout,
        limiter=limiter,
    )
    if not raw.strip():
        return None
    return json.loads(raw.decode("utf-8"))


def _comfy_json(base_url: str, path: str, payload: dict | None = None, timeout: int = 60) -> dict:
    url = f"{base_url.rstrip('/')}{path}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {"Content-Type": "application/json"} if data is not None else {}
    raw = _http_request(url, method="POST" if data is not None else "GET", headers=headers, data=data, timeout=timeout)
    return json.loads(raw.decode("utf-8"))


def _terminate_pod(pod_id: str) -> dict:
    _eprint(f"[SAFETY] Terminating RunPod pod {pod_id}...")
    _runpod_api("DELETE", f"/pods/{pod_id}")
    time.sleep(2)
    pods = _runpod_api("GET", "/pods")
    pod_list = pods if isinstance(pods, list) else (pods.get("pods", []) if isinstance(pods, dict) else [])
    still_active = [p for p in pod_list if isinstance(p, dict) and p.get("id") == pod_id]
    return {
        "terminated_pod_id": pod_id,
        "active_pods_total": len(pod_list),
        "target_still_present": bool(still_active),
    }


def cmd_pod_status(args: argparse.Namespace) -> None:
    pods = _runpod_api("GET", "/pods")
    pod_list = pods if isinstance(pods, list) else (pods.get("pods", []) if isinstance(pods, dict) else [])
    billing = None
    try:
        billing = _runpod_api("GET", "/billing")
    except RuntimeError as exc:
        billing = {"note": f"Could not fetch /billing: {exc}"}
    gpus_48gb = []
    try:
        cat = _runpod_api("GET", "/catalog/gpus")
        items = cat if isinstance(cat, list) else (cat.get("gpus", cat.get("data", [])) if isinstance(cat, dict) else [])
        for g in items:
            mem = g.get("memory") or g.get("memoryInGb") or g.get("memory_gb") or 0
            if isinstance(g, dict) and mem >= 48 and g.get("manufacturer", "NVIDIA") == "NVIDIA":
                gpus_48gb.append({
                    "id": g.get("id"),
                    "name": g.get("name"),
                    "memory_gb": mem,
                    "community": g.get("community"),
                    "secure": g.get("secure"),
                    "price": g.get("price"),
                })
        gpus_48gb.sort(key=lambda x: (x["memory_gb"], (x.get("price") or {}).get("secure") or 99))
    except RuntimeError as exc:
        gpus_48gb = [{"note": f"Could not fetch /catalog/gpus: {exc}"}]
    payload = {
        "active_pods_count": len(pod_list),
        "pods": pod_list,
        "billing": billing,
        "gpus_48gb_plus_count": len(gpus_48gb),
        "gpus_48gb_plus": gpus_48gb[:12],
        "checked_at_epoch": round(time.time(), 2),
    }
    _write_json(args.output, payload)


def cmd_pod_terminate(args: argparse.Namespace) -> None:
    res = _terminate_pod(args.pod_id)
    _write_json(args.output, res)
    if res["target_still_present"]:
        raise RuntimeError(f"Pod {args.pod_id} still appears active after DELETE!")


def cmd_prep_video(args: argparse.Namespace) -> None:
    if (args.frames - 1) % 4 != 0:
        raise RuntimeError(f"Wan 2.2 requires 4n+1 frames; got {args.frames}.")
    if args.width % 16 != 0 or args.height % 16 != 0:
        raise RuntimeError(f"Width/height should be multiples of 16; got {args.width}x{args.height}.")
    vf_parts = []
    if args.crop:
        vf_parts.append(f"crop={args.crop}")
    vf_parts.append(f"setpts=PTS/{args.speed:.4f}")
    vf_parts.append(f"fps={args.fps}")
    vf_parts.append(f"scale={args.width}:{args.height}:force_original_aspect_ratio=increase:flags=lanczos")
    vf_parts.append(f"crop={args.width}:{args.height}")
    out_mp4 = Path(args.out_mp4)
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-ss", f"{args.start:.3f}", "-t", f"{args.dur:.3f}", "-i", args.src,
        "-vf", ",".join(vf_parts),
        "-frames:v", str(args.frames),
        "-an",
        "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
        "-r", str(args.fps), str(out_mp4),
    ]
    _run_cmd(cmd)
    _write_json(args.output, {
        "out_mp4": str(out_mp4),
        "bytes": out_mp4.stat().st_size,
        "frames": args.frames,
        "fps": args.fps,
        "size": f"{args.width}x{args.height}",
        "speed": args.speed,
        "crop": args.crop,
        "audio_stripped": True,
    })


def cmd_trim_omni(args: argparse.Namespace) -> None:
    out_mp4 = Path(args.out_mp4)
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    frames = args.seconds * args.fps
    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-ss", f"{args.start:.3f}", "-i", args.src,
        "-frames:v", str(frames), "-an",
        "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
        "-r", str(args.fps), "-movflags", "+faststart", str(out_mp4),
    ]
    _run_cmd(cmd)
    _write_json(args.output, {
        "out_mp4": str(out_mp4),
        "bytes": out_mp4.stat().st_size,
        "start_s": args.start,
        "seconds": args.seconds,
        "frames": frames,
        "fps": args.fps,
        "audio_stripped": True,
    })


def cmd_check(args: argparse.Namespace) -> None:
    info = _comfy_json(args.url, "/object_info", timeout=60)
    needed = [
        "UNETLoader", "CLIPLoader", "VAELoader", "LoraLoaderModelOnly",
        "ModelSamplingSD3", "WanVaceToVideo", "TrimVideoLatent",
        "KSamplerAdvanced", "LoadVideo", "GetVideoComponents",
        "CreateVideo", "SaveVideo", "LoadImage",
        "OpenposePreprocessor", "DepthAnythingV2Preprocessor", "ImageScale",
    ]
    nodes = {n: (n in info) for n in needed}
    models = []
    if "UNETLoader" in info:
        models = [m for m in info["UNETLoader"]["input"]["required"]["unet_name"][0] if "wan" in m.lower()]
    loras = []
    if "LoraLoaderModelOnly" in info:
        loras = [l for l in info["LoraLoaderModelOnly"]["input"]["required"]["lora_name"][0] if "wan" in l.lower() or "light" in l.lower()]
    _write_json(args.output, {
        "url": args.url.rstrip("/"),
        "nodes": nodes,
        "missing_nodes": [k for k, ok in nodes.items() if not ok],
        "wan_models": models,
        "wan_loras": loras,
    })


def _upload_comfy(base_url: str, fp: Path) -> dict:
    boundary = "----HybridVACE" + uuid.uuid4().hex
    mime = mimetypes.guess_type(fp.name)[0] or "application/octet-stream"
    raw_file = fp.read_bytes()
    parts = [
        f'--{boundary}\r\nContent-Disposition: form-data; name="overwrite"\r\n\r\ntrue\r\n'.encode(),
        f'--{boundary}\r\nContent-Disposition: form-data; name="type"\r\n\r\ninput\r\n'.encode(),
        (
            f'--{boundary}\r\nContent-Disposition: form-data; name="image"; filename="{fp.name}"\r\n'
            f'Content-Type: {mime}\r\n\r\n'
        ).encode() + raw_file + b"\r\n",
        f"--{boundary}--\r\n".encode(),
    ]
    raw = _http_request(
        f"{base_url.rstrip('/')}/upload/image",
        method="POST",
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
        data=b"".join(parts),
        timeout=180,
    )
    return json.loads(raw.decode("utf-8"))


def cmd_upload(args: argparse.Namespace) -> None:
    uploaded = []
    for item in args.files:
        fp = Path(item)
        if not fp.is_file():
            raise RuntimeError(f"Upload file not found: {fp}")
        res = _upload_comfy(args.url, fp)
        uploaded.append({"file": str(fp), "response": res})
    _write_json(args.output, {"url": args.url.rstrip("/"), "uploaded": uploaded})


def _queue_and_poll(base_url: str, workflow: dict, tag: str, timeout_s: int = 1200) -> tuple[dict, float]:
    t0 = time.monotonic()
    resp = _comfy_json(base_url, "/prompt", {"prompt": workflow, "client_id": "vace-" + uuid.uuid4().hex[:8]})
    if resp.get("node_errors"):
        raise RuntimeError(f"NODE ERRORS for {tag}:\n{json.dumps(resp['node_errors'], indent=2)}")
    pid = resp["prompt_id"]
    _eprint(f"[{tag}] queued prompt_id={pid}")
    while True:
        elapsed = time.monotonic() - t0
        if elapsed > timeout_s:
            raise TimeoutError(f"[{tag}] timed out after {elapsed:.1f}s")
        time.sleep(4)
        hist = _comfy_json(base_url, f"/history/{pid}", timeout=30)
        if pid in hist:
            entry = hist[pid]
            status = entry.get("status", {})
            if status.get("status_str") == "error":
                raise RuntimeError(f"[{tag}] FAILED after {elapsed:.1f}s:\n{json.dumps(status, indent=2)}")
            if status.get("completed") or entry.get("outputs"):
                _eprint(f"[{tag}] COMPLETED in {elapsed:.1f}s")
                return entry, elapsed


def _download_outputs(base_url: str, entry: dict, dst_dir: Path, prefix: str) -> list[str]:
    dst_dir.mkdir(parents=True, exist_ok=True)
    saved = []
    for nid, out in entry.get("outputs", {}).items():
        for key in ("images", "videos", "gifs"):
            for item in out.get(key, []):
                qs = urllib.parse.urlencode({
                    "filename": item["filename"],
                    "subfolder": item.get("subfolder", ""),
                    "type": item.get("type", "output"),
                })
                raw = _http_request(f"{base_url.rstrip('/')}/view?{qs}", timeout=180)
                out_fp = dst_dir / f"{prefix}_{nid}_{item['filename']}"
                out_fp.write_bytes(raw)
                saved.append(str(out_fp))
    return saved


def cmd_controls(args: argparse.Namespace) -> None:
    stem = Path(args.clip).stem
    wf: dict = {
        "1": {"class_type": "LoadVideo", "inputs": {"file": args.clip}},
        "2": {"class_type": "GetVideoComponents", "inputs": {"video": ["1", 0]}},
    }
    if args.mode in ("pose", "both"):
        wf["10"] = {
            "class_type": "OpenposePreprocessor",
            "inputs": {
                "image": ["2", 0],
                "detect_hand": "disable",
                "detect_body": "enable",
                "detect_face": "disable",
                "resolution": 448,
                "scale_stick_for_xinsr_cn": "enable",
            },
        }
        wf["10s"] = {"class_type": "ImageScale", "inputs": {"image": ["10", 0], "upscale_method": "lanczos", "width": args.width, "height": args.height, "crop": "disabled"}}
        wf["11"] = {"class_type": "CreateVideo", "inputs": {"images": ["10s", 0], "fps": args.fps}}
        wf["12"] = {"class_type": "SaveVideo", "inputs": {"video": ["11", 0], "filename_prefix": f"ctrl/pose_{stem}", "format": "auto", "codec": "auto"}}
    if args.mode in ("depth", "both"):
        wf["20"] = {
            "class_type": "DepthAnythingV2Preprocessor",
            "inputs": {"image": ["2", 0], "ckpt_name": "depth_anything_v2_vitl.pth", "resolution": 448},
        }
        wf["20s"] = {"class_type": "ImageScale", "inputs": {"image": ["20", 0], "upscale_method": "lanczos", "width": args.width, "height": args.height, "crop": "disabled"}}
        wf["21"] = {"class_type": "CreateVideo", "inputs": {"images": ["20s", 0], "fps": args.fps}}
        wf["22"] = {"class_type": "SaveVideo", "inputs": {"video": ["21", 0], "filename_prefix": f"ctrl/depth_{stem}", "format": "auto", "codec": "auto"}}
    entry, elapsed = _queue_and_poll(args.url, wf, f"controls_{args.mode}", timeout_s=600)
    saved = _download_outputs(args.url, entry, Path(args.out_dir), f"ctrl_{stem}")
    _write_json(args.output, {"clip": args.clip, "mode": args.mode, "elapsed_s": round(elapsed, 2), "files": saved})


def _build_vace_wf(args: argparse.Namespace, prompt_text: str, neg_text: str) -> dict:
    use_l = not args.no_lightning
    steps = 4 if use_l else 20
    split = 2 if use_l else 10
    cfg = 1.0 if use_l else 3.5
    wf: dict = {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "wan2.2_fun_vace_high_noise_14B_fp8_scaled.safetensors", "weight_dtype": "default"}},
        "2": {"class_type": "UNETLoader", "inputs": {"unet_name": "wan2.2_fun_vace_low_noise_14B_fp8_scaled.safetensors", "weight_dtype": "default"}},
        "3": {"class_type": "CLIPLoader", "inputs": {"clip_name": "umt5_xxl_fp8_e4m3fn_scaled.safetensors", "type": "wan", "device": "default"}},
        "4": {"class_type": "VAELoader", "inputs": {"vae_name": "wan_2.1_vae.safetensors"}},
        "5": {"class_type": "CLIPTextEncode", "inputs": {"text": prompt_text, "clip": ["3", 0]}},
        "6": {"class_type": "CLIPTextEncode", "inputs": {"text": neg_text, "clip": ["3", 0]}},
        "7": {"class_type": "LoadImage", "inputs": {"image": args.ref}},
        "8": {"class_type": "LoadVideo", "inputs": {"file": args.control}},
        "9": {"class_type": "GetVideoComponents", "inputs": {"video": ["8", 0]}},
        "10": {
            "class_type": "WanVaceToVideo",
            "inputs": {
                "positive": ["5", 0], "negative": ["6", 0], "vae": ["4", 0],
                "width": args.width, "height": args.height, "length": args.frames,
                "batch_size": 1, "strength": args.strength,
                "control_video": ["9", 0], "reference_image": ["7", 0],
            },
        },
    }
    hi_model, lo_model = ["1", 0], ["2", 0]
    if use_l:
        wf["11"] = {"class_type": "LoraLoaderModelOnly", "inputs": {"model": hi_model, "lora_name": "wan2.2_t2v_lightx2v_4steps_lora_v1.1_high_noise.safetensors", "strength_model": 1.0}}
        wf["12"] = {"class_type": "LoraLoaderModelOnly", "inputs": {"model": lo_model, "lora_name": "wan2.2_t2v_lightx2v_4steps_lora_v1.1_low_noise.safetensors", "strength_model": 1.0}}
        hi_model, lo_model = ["11", 0], ["12", 0]
    wf["13"] = {"class_type": "ModelSamplingSD3", "inputs": {"model": hi_model, "shift": 8.0}}
    wf["14"] = {"class_type": "ModelSamplingSD3", "inputs": {"model": lo_model, "shift": 8.0}}
    wf["15"] = {
        "class_type": "KSamplerAdvanced",
        "inputs": {
            "model": ["13", 0], "add_noise": "enable", "noise_seed": args.seed,
            "steps": steps, "cfg": cfg, "sampler_name": "euler", "scheduler": "simple",
            "positive": ["10", 0], "negative": ["10", 1], "latent_image": ["10", 2],
            "start_at_step": 0, "end_at_step": split, "return_with_leftover_noise": "enable",
        },
    }
    wf["16"] = {
        "class_type": "KSamplerAdvanced",
        "inputs": {
            "model": ["14", 0], "add_noise": "disable", "noise_seed": 0,
            "steps": steps, "cfg": cfg, "sampler_name": "euler", "scheduler": "simple",
            "positive": ["10", 0], "negative": ["10", 1], "latent_image": ["15", 0],
            "start_at_step": split, "end_at_step": steps, "return_with_leftover_noise": "disable",
        },
    }
    wf["17"] = {"class_type": "TrimVideoLatent", "inputs": {"samples": ["16", 0], "trim_amount": ["10", 3]}}
    wf["18"] = {"class_type": "VAEDecode", "inputs": {"samples": ["17", 0], "vae": ["4", 0]}}
    wf["19"] = {"class_type": "CreateVideo", "inputs": {"images": ["18", 0], "fps": args.fps}}
    wf["20"] = {"class_type": "SaveVideo", "inputs": {"video": ["19", 0], "filename_prefix": f"vace/{args.exp}", "format": "auto", "codec": "auto"}}
    return wf


def cmd_run(args: argparse.Namespace) -> None:
    if (args.frames - 1) % 4 != 0:
        raise RuntimeError(f"Wan 2.2 requires 4n+1 frames; got {args.frames}.")
    prompt_text = Path(args.prompt_file).read_text(encoding="utf-8").strip() if args.prompt_file else args.prompt
    if not prompt_text:
        raise RuntimeError("Pass --prompt or --prompt-file.")
    neg_text = Path(args.neg_file).read_text(encoding="utf-8").strip() if args.neg_file else DEFAULT_NEG_PROMPT

    out_dir = Path(args.out_dir)
    wf_dir = out_dir / "workflows"
    wf_dir.mkdir(parents=True, exist_ok=True)
    wf = _build_vace_wf(args, prompt_text, neg_text)
    wf_fp = wf_dir / f"{args.exp}.json"
    wf_fp.write_text(json.dumps(wf, indent=2), encoding="utf-8")

    auto_term = None
    try:
        entry, elapsed = _queue_and_poll(args.url, wf, args.exp, timeout_s=1200)
        est_usd = (elapsed / 3600.0) * args.rate_hr
        saved = _download_outputs(args.url, entry, out_dir, args.exp)
        if est_usd >= args.max_usd and args.pod_id:
            auto_term = _terminate_pod(args.pod_id)
        _write_json(args.output, {
            "exp": args.exp,
            "ref": args.ref,
            "control": args.control,
            "size": f"{args.width}x{args.height}",
            "frames": args.frames,
            "fps": args.fps,
            "seed": args.seed,
            "lightning": not args.no_lightning,
            "strength": args.strength,
            "elapsed_s": round(elapsed, 2),
            "est_usd": round(est_usd, 4),
            "max_usd": args.max_usd,
            "auto_terminated": auto_term,
            "workflow_json": str(wf_fp),
            "files": saved,
        })
    except Exception:
        if args.pod_id and args.terminate_on_error:
            try:
                _terminate_pod(args.pod_id)
            except Exception as term_exc:
                _eprint(f"[SAFETY] Auto-terminate attempt failed: {term_exc}")
        raise


def cmd_showcase(args: argparse.Namespace) -> None:
    if len(args.inputs) != 4:
        raise RuntimeError(f"Expected exactly 4 input MP4s for 2x2 showcase; got {len(args.inputs)}.")
    out_mp4 = Path(args.out_mp4)
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-y", "-v", "error"]
    for p in args.inputs:
        cmd += ["-i", p]
    if args.audio_from:
        cmd += ["-i", args.audio_from]
    flt = (
        "[0:v]scale=640:360:force_original_aspect_ratio=increase,crop=640:360,fps=24[v0];"
        "[1:v]scale=640:360:force_original_aspect_ratio=increase,crop=640:360,fps=24[v1];"
        "[2:v]scale=640:360:force_original_aspect_ratio=increase,crop=640:360,fps=24[v2];"
        "[3:v]scale=640:360:force_original_aspect_ratio=increase,crop=640:360,fps=24[v3];"
        "[v0][v1]hstack=inputs=2[top];[v2][v3]hstack=inputs=2[bot];[top][bot]vstack=inputs=2[vout]"
    )
    cmd += ["-filter_complex", flt, "-map", "[vout]"]
    if args.audio_from:
        cmd += ["-map", "4:a:0?", "-c:a", "aac", "-b:a", "192k", "-ar", "48000"]
    cmd += [
        "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p",
        "-shortest", "-movflags", "+faststart", str(out_mp4),
    ]
    _run_cmd(cmd)
    _write_json(args.output, {"out_mp4": str(out_mp4), "bytes": out_mp4.stat().st_size, "inputs": args.inputs})


def cmd_build_loop(args: argparse.Namespace) -> None:
    dur = float(_run_cmd([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "csv=p=0", args.src,
    ]))
    xf = args.crossfade
    mid = dur - 2.0 * xf
    if mid <= 0.1:
        raise RuntimeError(f"Video duration {dur:.2f}s too short for crossfade {xf:.2f}s.")
    out_mp4 = Path(args.out_mp4)
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    flt = (
        f"[0:v]split=2[va][vb];[va]trim={xf:.3f}:{dur:.3f},setpts=PTS-STARTPTS[vbody];"
        f"[vb]trim=0:{xf:.3f},setpts=PTS-STARTPTS[vhead];"
        f"[vbody]split=2[vm][vt];[vm]trim=0:{mid:.3f},setpts=PTS-STARTPTS[vmain];"
        f"[vt]trim={mid:.3f}:{mid+xf:.3f},setpts=PTS-STARTPTS[vtail];"
        f"[vtail][vhead]xfade=transition=fade:duration={xf:.3f}:offset=0[vseam];"
        f"[vmain][vseam]concat=n=2:v=1:a=0[vout];"
        f"[0:a]asplit=2[aa][ab];[aa]atrim={xf:.3f}:{dur:.3f},asetpts=PTS-STARTPTS[abody];"
        f"[ab]atrim=0:{xf:.3f},asetpts=PTS-STARTPTS[ahead];"
        f"[abody]asplit=2[am][at];[am]atrim=0:{mid:.3f},asetpts=PTS-STARTPTS[amain];"
        f"[at]atrim={mid:.3f}:{mid+xf:.3f},asetpts=PTS-STARTPTS[atail];"
        f"[atail][ahead]acrossfade=d={xf:.3f}[aseam];"
        f"[amain][aseam]concat=n=2:v=0:a=1,loudnorm=I=-14.0:TP=-1.5:LRA=11[aout]"
    )
    _run_cmd([
        "ffmpeg", "-y", "-v", "error", "-i", args.src, "-filter_complex", flt,
        "-map", "[vout]", "-map", "[aout]",
        "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", str(out_mp4),
    ])
    _write_json(args.output, {
        "out_mp4": str(out_mp4),
        "bytes": out_mp4.stat().st_size,
        "source_duration_s": round(dur, 3),
        "loop_duration_s": round(dur - xf, 3),
        "crossfade_s": xf,
    })


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description="Hybrid Anime Action Pipeline CLI (RunPod + ComfyUI + FFmpeg)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("pod-status", help="Read-only RunPod balance/pods check.")
    p.add_argument("--output", required=True)
    p.set_defaults(func=cmd_pod_status)

    p = sub.add_parser("pod-terminate", help="Hard DELETE RunPod pod and confirm termination.")
    p.add_argument("--pod-id", required=True)
    p.add_argument("--output", required=True)
    p.set_defaults(func=cmd_pod_terminate)

    p = sub.add_parser("prep-video", help="Crop, ramp, strip audio, enforce 4n+1 frames.")
    p.add_argument("--src", required=True)
    p.add_argument("--start", type=float, required=True)
    p.add_argument("--dur", type=float, required=True)
    p.add_argument("--speed", type=float, required=True)
    p.add_argument("--crop", default="")
    p.add_argument("--width", type=int, default=832)
    p.add_argument("--height", type=int, default=480)
    p.add_argument("--frames", type=int, required=True)
    p.add_argument("--fps", type=int, required=True)
    p.add_argument("--out-mp4", required=True)
    p.add_argument("--output", required=True)
    p.set_defaults(func=cmd_prep_video)

    p = sub.add_parser("trim-omni", help="Exact integer-second -an slice for Omni V2V.")
    p.add_argument("--src", required=True)
    p.add_argument("--start", type=float, required=True)
    p.add_argument("--seconds", type=int, required=True)
    p.add_argument("--fps", type=int, required=True)
    p.add_argument("--out-mp4", required=True)
    p.add_argument("--output", required=True)
    p.set_defaults(func=cmd_trim_omni)

    p = sub.add_parser("check", help="Check ComfyUI /object_info nodes & Wan 2.2 weights.")
    p.add_argument("--url", required=True)
    p.add_argument("--output", required=True)
    p.set_defaults(func=cmd_check)

    p = sub.add_parser("upload", help="Upload reference PNGs / control MP4s to ComfyUI input/.")
    p.add_argument("--url", required=True)
    p.add_argument("--files", nargs="+", required=True)
    p.add_argument("--output", required=True)
    p.set_defaults(func=cmd_upload)

    p = sub.add_parser("controls", help="Extract body-only OpenPose and/or Depth scaled cleanly.")
    p.add_argument("--url", required=True)
    p.add_argument("--clip", required=True)
    p.add_argument("--mode", choices=["pose", "depth", "both"], required=True)
    p.add_argument("--width", type=int, default=832)
    p.add_argument("--height", type=int, default=480)
    p.add_argument("--fps", type=int, required=True)
    p.add_argument("--out-dir", required=True)
    p.add_argument("--output", required=True)
    p.set_defaults(func=cmd_controls)

    p = sub.add_parser("run", help="Execute native Wan 2.2 Fun VACE A14B FP8 workflow.")
    p.add_argument("--url", required=True)
    p.add_argument("--pod-id", required=True)
    p.add_argument("--exp", required=True)
    p.add_argument("--ref", required=True)
    p.add_argument("--control", required=True)
    p.add_argument("--prompt", default="")
    p.add_argument("--prompt-file", default="")
    p.add_argument("--neg-file", default="")
    p.add_argument("--width", type=int, default=832)
    p.add_argument("--height", type=int, default=480)
    p.add_argument("--frames", type=int, required=True)
    p.add_argument("--fps", type=int, required=True)
    p.add_argument("--seed", type=int, required=True)
    p.add_argument("--strength", type=float, default=1.0)
    p.add_argument("--no-lightning", action="store_true")
    p.add_argument("--rate-hr", type=float, required=True)
    p.add_argument("--max-usd", type=float, required=True)
    p.add_argument("--terminate-on-error", action="store_true")
    p.add_argument("--out-dir", required=True)
    p.add_argument("--output", required=True)
    p.set_defaults(func=cmd_run)

    p = sub.add_parser("showcase", help="Build 1280x720 2x2 comparison MP4 from 4 clips.")
    p.add_argument("--inputs", nargs="+", required=True)
    p.add_argument("--audio-from", default="")
    p.add_argument("--out-mp4", required=True)
    p.add_argument("--output", required=True)
    p.set_defaults(func=cmd_showcase)

    p = sub.add_parser("build-loop", help="Build seamless AV crossfade loop MP4.")
    p.add_argument("--src", required=True)
    p.add_argument("--crossfade", type=float, required=True)
    p.add_argument("--out-mp4", required=True)
    p.add_argument("--output", required=True)
    p.set_defaults(func=cmd_build_loop)
    return ap


def main() -> int:
    ap = build_parser()
    args = ap.parse_args()
    try:
        args.func(args)
        return 0
    except Exception as exc:
        _eprint(f"ERROR: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
