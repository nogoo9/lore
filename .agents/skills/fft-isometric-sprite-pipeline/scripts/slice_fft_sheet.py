"""Slice a 4-pose Gemini Final Fantasy Tactics isometric sprite sheet into
bottom-aligned transparent RGBA PNGs using corner flood-fill chroma removal.
"""

import argparse
import json
from pathlib import Path
from typing import Any

import cv2
import numpy as np
from PIL import Image


def write_report(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"Success! Report written to: {path}", flush=True)


def parse_slot_map(spec: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for pair in spec.split(","):
        pair = pair.strip()
        if not pair:
            continue
        k, v = pair.split("=", 1)
        out[k.strip().lower()] = int(v.strip())
    return out


def extract_centered(
    arr: np.ndarray,
    bg_connected: np.ndarray,
    span: tuple[int, int],
    size: int,
    padding_ratio: float,
    bottom_pad: int,
) -> Image.Image:
    x0, x1 = span
    sub = arr[:, x0:x1].copy()
    sub_bg = bg_connected[:, x0:x1]
    sub[sub_bg, 3] = 0
    sub[~sub_bg, 3] = 255
    ys, xs = np.where(~sub_bg)
    if len(xs) == 0:
        raise ValueError(f"Empty sprite span {span}")
    crop = Image.fromarray(sub).crop((int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1))
    cw, ch = crop.size
    inner = int(size * padding_ratio)
    scale = min(inner / cw, inner / ch)
    nw, nh = max(1, int(round(cw * scale))), max(1, int(round(ch * scale)))
    resized = crop.resize((nw, nh), Image.Resampling.NEAREST)
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    canvas.paste(resized, ((size - nw) // 2, size - bottom_pad - nh), resized)
    return canvas


def main() -> int:
    ap = argparse.ArgumentParser(description="Slice Gemini isometric sprite sheets cleanly")
    ap.add_argument("--sheet", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--size", type=int, default=192)
    ap.add_argument("--threshold", type=float, default=14.0)
    ap.add_argument("--mirror-slots", default="", help="Classic FFT 2-base-pose reuse, e.g. sw=1,nw=2")
    ap.add_argument("--direct-slots", default="", help="All 4 distinct angles, e.g. se=0,ne=1,nw=2,sw=3")
    ap.add_argument("--animation-strip", action="store_true", help="Slice all spans as sequential animation frames and emit a preview GIF")
    ap.add_argument("--out-prefix", default="frame_", help="Filename prefix used with --animation-strip")
    ap.add_argument("--frame-ms", type=int, default=200, help="Frame duration in ms for --animation-strip GIF")
    ap.add_argument("--padding-ratio", type=float, default=0.88)
    ap.add_argument("--bottom-pad", type=int, default=8)
    ap.add_argument("--preview-scale", type=int, default=2)
    ap.add_argument("--min-width", type=int, default=40)
    ap.add_argument("--output", required=True)
    args = ap.parse_args()

    try:
        sheet = Path(args.sheet).resolve()
        out_dir = Path(args.out_dir).resolve()
        out_dir.mkdir(parents=True, exist_ok=True)

        arr = np.array(Image.open(sheet).convert("RGBA"))
        h, w = arr.shape[:2]
        bg = np.median(arr[:20, :20, :3].reshape(-1, 3), axis=0)
        dist = np.linalg.norm(arr[:, :, :3].astype(np.float32) - bg.astype(np.float32), axis=-1)
        inv = (dist <= args.threshold).astype(np.uint8)

        # Flood-fill from outer corners so dark interior outlines/eyes/clothes stay opaque.
        ff = inv.copy()
        mask_ff = np.zeros((h + 2, w + 2), np.uint8)
        for seed in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
            if ff[seed[1], seed[0]] == 1:
                cv2.floodFill(ff, mask_ff, seed, 2)
        bg_connected = ff == 2

        col_sum = (~bg_connected).sum(axis=0)
        in_sp = col_sum > 5
        spans: list[tuple[int, int]] = []
        start = None
        for x in range(w):
            if in_sp[x] and start is None:
                start = x
            elif not in_sp[x] and start is not None:
                if x - start >= args.min_width:
                    spans.append((start, x))
                start = None
        if start is not None and w - start >= args.min_width:
            spans.append((start, w))

        if len(spans) < 2:
            raise RuntimeError(f"Expected >=2 sprite columns, found {len(spans)}: {spans}")

        if args.animation_strip:
            written = []
            metrics = []
            strip = Image.new("RGBA", (args.size * len(spans), args.size), (18, 20, 28, 255))
            gif_frames = []
            for i, span in enumerate(spans):
                fr = extract_centered(arr, bg_connected, span, args.size, args.padding_ratio, args.bottom_pad)
                dst = out_dir / f"{args.out_prefix}{i}.png"
                fr.save(dst)
                strip.alpha_composite(fr, (i * args.size, 0))
                bg_fr = Image.new("RGBA", (args.size, args.size), (24, 28, 40, 255))
                bg_fr.alpha_composite(fr, (0, 0))
                gif_frames.append(
                    bg_fr.resize((args.size * args.preview_scale, args.size * args.preview_scale), Image.Resampling.NEAREST).convert(
                        "P", palette=Image.Palette.ADAPTIVE
                    )
                )
                bb = fr.getbbox()
                metrics.append({"frame": i, "bbox": list(bb) if bb else None, "h": (bb[3] - bb[1]) if bb else 0})
                written.append(str(dst))

            prev_path = out_dir / f"{args.out_prefix}strip.png"
            strip.resize((strip.width * args.preview_scale, strip.height * args.preview_scale), Image.Resampling.NEAREST).save(prev_path)
            gif_path = out_dir / f"{args.out_prefix}loop.gif"
            gif_frames[0].save(gif_path, save_all=True, append_images=gif_frames[1:], duration=args.frame_ms, loop=0)

            write_report(
                Path(args.output),
                {
                    "status": "ok",
                    "mode": "animation-strip",
                    "bg_rgb": [round(float(v), 1) for v in bg],
                    "detected_spans": spans,
                    "size": args.size,
                    "metrics": metrics,
                    "files": written,
                    "preview": str(prev_path),
                    "gif": str(gif_path),
                },
            )
            return 0

        frames: dict[str, Image.Image] = {}
        mode = ""
        if args.direct_slots:
            mode = "direct"
            sm = parse_slot_map(args.direct_slots)
            for key in ("se", "ne", "nw", "sw"):
                frames[key] = extract_centered(arr, bg_connected, spans[sm[key]], args.size, args.padding_ratio, args.bottom_pad)
        elif args.mirror_slots:
            mode = "mirror"
            sm = parse_slot_map(args.mirror_slots)
            if "sw" in sm and "nw" in sm:
                sw = extract_centered(arr, bg_connected, spans[sm["sw"]], args.size, args.padding_ratio, args.bottom_pad)
                nw = extract_centered(arr, bg_connected, spans[sm["nw"]], args.size, args.padding_ratio, args.bottom_pad)
                frames = {
                    "sw": sw,
                    "nw": nw,
                    "se": sw.transpose(Image.Transpose.FLIP_LEFT_RIGHT),
                    "ne": nw.transpose(Image.Transpose.FLIP_LEFT_RIGHT),
                }
            elif "se" in sm and "ne" in sm:
                se = extract_centered(arr, bg_connected, spans[sm["se"]], args.size, args.padding_ratio, args.bottom_pad)
                ne = extract_centered(arr, bg_connected, spans[sm["ne"]], args.size, args.padding_ratio, args.bottom_pad)
                frames = {
                    "se": se,
                    "ne": ne,
                    "sw": se.transpose(Image.Transpose.FLIP_LEFT_RIGHT),
                    "nw": ne.transpose(Image.Transpose.FLIP_LEFT_RIGHT),
                }
            else:
                raise ValueError("--mirror-slots must specify sw=i,nw=j or se=i,ne=j")
        else:
            # Default: use direct if 4 spans found, else classic mirror from slots 1 and 2 (or 0 and 1).
            if len(spans) >= 4:
                mode = "auto-direct"
                for key, idx in (("se", 0), ("ne", 1), ("nw", 2), ("sw", 3)):
                    frames[key] = extract_centered(arr, bg_connected, spans[idx], args.size, args.padding_ratio, args.bottom_pad)
            else:
                mode = "auto-mirror"
                sw = extract_centered(arr, bg_connected, spans[0], args.size, args.padding_ratio, args.bottom_pad)
                nw = extract_centered(arr, bg_connected, spans[1], args.size, args.padding_ratio, args.bottom_pad)
                frames = {
                    "sw": sw,
                    "nw": nw,
                    "se": sw.transpose(Image.Transpose.FLIP_LEFT_RIGHT),
                    "ne": nw.transpose(Image.Transpose.FLIP_LEFT_RIGHT),
                }

        ordered = (("00_iso_se.png", "se"), ("01_iso_ne.png", "ne"), ("02_iso_nw.png", "nw"), ("03_iso_sw.png", "sw"))
        written = []
        strip = Image.new("RGBA", (args.size * 4, args.size), (18, 20, 28, 255))
        for i, (fname, key) in enumerate(ordered):
            dst = out_dir / fname
            frames[key].save(dst)
            strip.alpha_composite(frames[key], (i * args.size, 0))
            written.append(str(dst))

        prev_path = out_dir.parent / f"{out_dir.name}_preview.png"
        strip.resize((strip.width * args.preview_scale, strip.height * args.preview_scale), Image.Resampling.NEAREST).save(prev_path)

        write_report(
            Path(args.output),
            {
                "status": "ok",
                "mode": mode,
                "bg_rgb": [round(float(v), 1) for v in bg],
                "detected_spans": spans,
                "size": args.size,
                "files": written,
                "preview": str(prev_path),
            },
        )
        return 0
    except Exception as exc:
        write_report(Path(args.output), {"status": "error", "error": f"{type(exc).__name__}: {exc}"})
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
