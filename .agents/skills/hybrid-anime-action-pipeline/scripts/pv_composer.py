#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow>=10.0.0"]
# ///
"""Local $0 sakuga post-edit & dual-subtitle PV helper (run with `uv run`).

Subcommands (every subcommand writes structured JSON to --output):
  vo-subs      Measure exact speech edges & internal pauses in WAV stems -> .srt + styled serif .ass
  mux-subs     Mux lossless soft-subbed MP4 (mov_text) and/or styled burned-in hard-subbed MP4
  stark-flash  Create 2f dark/cream thresholded sakuga impact flash PNGs with crimson border
"""
from __future__ import annotations

import argparse
import array
import json
from pathlib import Path
import subprocess
import sys
import wave

from PIL import Image, ImageDraw


def _write_json(path: str, payload: dict) -> None:
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"Success! Data written to: {out}")


def _run(cmd: list[str]) -> None:
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"Command failed ({' '.join(cmd[:6])}):\n{proc.stderr[-800:]}")


def _fmt_srt(t: float) -> str:
    ms_total = max(0, int(round(t * 1000)))
    h, rem = divmod(ms_total, 3600000)
    m, rem = divmod(rem, 60000)
    s, ms = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def _fmt_ass(t: float) -> str:
    cs_total = max(0, int(round(t * 100)))
    h, rem = divmod(cs_total, 360000)
    m, rem = divmod(rem, 6000)
    s, cs = divmod(rem, 100)
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def _detect_segments(wav_path: Path, offset_s: float, min_gap_s: float = 0.15) -> list[tuple[float, float]]:
    with wave.open(str(wav_path), "rb") as w:
        sr = w.getframerate()
        ch = w.getnchannels()
        sw = w.getsampwidth()
        raw = w.readframes(w.getnframes())
    if sw != 2:
        raise RuntimeError(f"Only 16-bit PCM WAV supported ({wav_path})")
    arr = array.array("h")
    arr.frombytes(raw)
    vals = list(arr)
    if ch > 1:
        vals = [int(sum(vals[i:i + ch]) / ch) for i in range(0, len(vals), ch)]
    win = max(1, int(sr * 0.02))
    thresh = 0.015 * 32768
    active = []
    for i in range(0, len(vals), win):
        pk = max(abs(x) for x in vals[i:i + win])
        active.append(pk > thresh)
    # Collapse active runs split by silences >= min_gap_s
    segs: list[tuple[float, float]] = []
    start_idx = None
    sil_count = 0
    gap_wins = max(1, int(round(min_gap_s / 0.02)))
    for i, on in enumerate(active):
        if on:
            if start_idx is None:
                start_idx = i
            sil_count = 0
        elif start_idx is not None:
            sil_count += 1
            if sil_count >= gap_wins:
                end_idx = i - sil_count + 1
                segs.append((offset_s + start_idx * 0.02, offset_s + end_idx * 0.02))
                start_idx = None
                sil_count = 0
    if start_idx is not None:
        segs.append((offset_s + start_idx * 0.02, offset_s + len(active) * 0.02))
    return segs


def cmd_vo_subs(args: argparse.Namespace) -> None:
    """Each --cue is 'wav_path|offset_s|text' (split sentences using '||')."""
    cues: list[dict] = []
    for spec in args.cue:
        parts = spec.split("|", 2)
        if len(parts) != 3:
            raise RuntimeError(f"Invalid --cue format '{spec}'. Use 'wav_path|offset_s|text'.")
        wav_fp = Path(parts[0])
        offset_s = float(parts[1])
        texts = [t.strip() for t in parts[2].split("||") if t.strip()]
        segs = _detect_segments(wav_fp, offset_s, args.min_gap)
        if len(texts) == len(segs):
            pairs = list(zip(segs, texts))
        else:
            full = (segs[0][0], segs[-1][1]) if segs else (offset_s, offset_s + 1.0)
            pairs = [(full, " ".join(texts))]
        for (t0, t1), line in pairs:
            cues.append({"start": round(t0, 3), "end": round(t1 + args.tail_pad, 3), "text": line})

    srt_lines = []
    for idx, c in enumerate(cues, 1):
        srt_lines.append(f"{idx}\n{_fmt_srt(c['start'])} --> {_fmt_srt(c['end'])}\n{c['text']}\n")
    out_srt = Path(args.out_srt)
    out_srt.parent.mkdir(parents=True, exist_ok=True)
    out_srt.write_text("\n".join(srt_lines), encoding="utf-8")

    ass_header = (
        "[Script Info]\n"
        f"Title: {args.title}\n"
        "ScriptType: v4.00+\n"
        f"PlayResX: {args.width}\n"
        f"PlayResY: {args.height}\n"
        "ScaledBorderAndShadow: yes\n\n"
        "[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
        "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, "
        "Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
        f"Style: AnimeSerif,{args.font},{args.font_size},&H00CEE5EF,&H00CEE5EF,&H200A0908,&H90080706,"
        f"0,0,0,0,100,100,1.2,0,1,1.8,1.2,2,180,180,{args.margin_v},1\n\n"
        "[Events]\n"
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
    )
    ass_events = [
        f"Dialogue: 0,{_fmt_ass(c['start'])},{_fmt_ass(c['end'])},AnimeSerif,,0,0,0,,{c['text']}"
        for c in cues
    ]
    out_ass = Path(args.out_ass)
    out_ass.parent.mkdir(parents=True, exist_ok=True)
    out_ass.write_text(ass_header + "\n".join(ass_events) + "\n", encoding="utf-8")
    _write_json(args.output, {"out_srt": str(out_srt), "out_ass": str(out_ass), "cues": cues})


def cmd_mux_subs(args: argparse.Namespace) -> None:
    res: dict = {"src": args.src}
    if args.out_soft:
        out_s = Path(args.out_soft)
        out_s.parent.mkdir(parents=True, exist_ok=True)
        _run([
            "ffmpeg", "-y", "-v", "error", "-i", args.src, "-i", args.srt,
            "-c:v", "copy", "-c:a", "copy", "-c:s", "mov_text",
            "-metadata:s:s:0", "language=eng", "-metadata:s:s:0", "title=English",
            "-disposition:s:0", "default", "-movflags", "+faststart", str(out_s),
        ])
        res["out_soft"] = str(out_s)
        res["soft_bytes"] = out_s.stat().st_size
    if args.out_hard:
        out_h = Path(args.out_hard)
        out_h.parent.mkdir(parents=True, exist_ok=True)
        ass_path = str(Path(args.ass).resolve()).replace("\\", "/").replace(":", r"\:")
        _run([
            "ffmpeg", "-y", "-v", "error", "-i", args.src,
            "-vf", f"ass='{ass_path}'",
            "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p",
            "-c:a", "copy", "-movflags", "+faststart", str(out_h),
        ])
        res["out_hard"] = str(out_h)
        res["hard_bytes"] = out_h.stat().st_size
    _write_json(args.output, res)


def cmd_stark_flash(args: argparse.Namespace) -> None:
    im = Image.open(args.src).convert("RGB")
    w, h = im.size
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    saved = []
    for mode, border_w in (("dark", 6), ("cream", 10)):
        g = im.convert("L").point(lambda v: 245 if v > args.threshold else 15)
        bg = Image.new("RGB", (w, h), (14, 15, 19))
        hi = Image.new("RGB", (w, h), (239, 229, 206))
        rgb = Image.composite(hi, bg, g if mode == "cream" else g.point(lambda v: 255 - v))
        ImageDraw.Draw(rgb).rectangle((0, 0, w - 1, h - 1), outline=(158, 31, 42), width=border_w)
        out_fp = out_dir / f"flash_{mode}.png"
        rgb.save(out_fp)
        saved.append(str(out_fp))
    _write_json(args.output, {"src": args.src, "threshold": args.threshold, "files": saved})


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description="Local $0 Sakuga & Dual-Subtitle PV Composer")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("vo-subs", help="Build pause-split .srt and styled .ass from WAV stems.")
    p.add_argument("--cue", action="append", required=True, help="wav_path|offset_s|text (use || to split on internal pause)")
    p.add_argument("--title", default="Anime Character PV")
    p.add_argument("--width", type=int, default=1280)
    p.add_argument("--height", type=int, default=720)
    p.add_argument("--font", default="serif", help="Font name (e.g. 'serif', 'Palatino Linotype' on Windows, 'Palatino' on macOS, 'Liberation Serif' on Linux)")
    p.add_argument("--font-size", type=int, default=26)
    p.add_argument("--margin-v", type=int, default=16)
    p.add_argument("--min-gap", type=float, default=0.15)
    p.add_argument("--tail-pad", type=float, default=0.25)
    p.add_argument("--out-srt", required=True)
    p.add_argument("--out-ass", required=True)
    p.add_argument("--output", required=True)
    p.set_defaults(func=cmd_vo_subs)

    p = sub.add_parser("mux-subs", help="Export lossless soft-subbed and/or styled hard-subbed MP4.")
    p.add_argument("--src", required=True)
    p.add_argument("--srt", required=True)
    p.add_argument("--ass", default="")
    p.add_argument("--out-soft", default="")
    p.add_argument("--out-hard", default="")
    p.add_argument("--output", required=True)
    p.set_defaults(func=cmd_mux_subs)

    p = sub.add_parser("stark-flash", help="Generate 2f dark/cream thresholded impact flash PNGs.")
    p.add_argument("--src", required=True)
    p.add_argument("--threshold", type=int, default=135)
    p.add_argument("--out-dir", required=True)
    p.add_argument("--output", required=True)
    p.set_defaults(func=cmd_stark_flash)
    return ap


def main() -> int:
    args = build_parser().parse_args()
    try:
        args.func(args)
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr, flush=True)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
