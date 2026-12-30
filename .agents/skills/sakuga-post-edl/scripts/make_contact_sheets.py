# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow>=10.0"]
# ///
"""Extract labeled contact sheets (default 2 fps, 4x5 grid) for the sakuga-choreographer EDL review.

Usage:
  uv run scripts/make_contact_sheets.py --src input.mp4 --out-dir ./sheets --fps 2 --output summary.json
"""
import argparse, json, math, os, pathlib, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont

def load_font(size):
    for cand in (
        "DejaVuSansMono-Bold.ttf",
        "LiberationMono-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
        "/System/Library/Fonts/Menlo.ttc",
        r"C:\Windows\Fonts\consolab.ttf",
    ):
        try:
            return ImageFont.truetype(cand, size)
        except OSError:
            continue
    return ImageFont.load_default()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--fps", type=float, default=2.0)
    ap.add_argument("--cols", type=int, default=4)
    ap.add_argument("--rows", type=int, default=5)
    ap.add_argument("--tile-w", type=int, default=384)
    ap.add_argument("--tile-h", type=int, default=216)
    ap.add_argument("--output", required=True)
    args = ap.parse_args()

    out_dir = pathlib.Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    per_sheet = args.cols * args.rows
    font = load_font(22)

    with tempfile.TemporaryDirectory(prefix="sakuga_sheets_") as tmp:
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-i", args.src,
             "-vf", f"fps={args.fps},scale={args.tile_w}:{args.tile_h}",
             os.path.join(tmp, "f_%04d.jpg")],
            check=True,
        )
        frames = sorted(p for p in pathlib.Path(tmp).glob("f_*.jpg"))
        sheets = []
        n_sheets = math.ceil(len(frames) / per_sheet)
        for s_idx in range(n_sheets):
            chunk = frames[s_idx * per_sheet:(s_idx + 1) * per_sheet]
            canvas = Image.new("RGB", (args.cols * args.tile_w, args.rows * args.tile_h), (10, 10, 14))
            dr = ImageDraw.Draw(canvas)
            for k, fp in enumerate(chunk):
                gi = s_idx * per_sheet + k
                t_s = gi / args.fps
                im = Image.open(fp).convert("RGB")
                cx = (k % args.cols) * args.tile_w
                cy = (k // args.cols) * args.tile_h
                canvas.paste(im, (cx, cy))
                lbl = f"t={t_s:05.2f}s"
                dr.rectangle((cx + 4, cy + 4, cx + 124, cy + 32), fill=(0, 0, 0))
                dr.text((cx + 8, cy + 6), lbl, font=font, fill=(255, 224, 96))
            sp = out_dir / f"sheet_{args.fps:g}fps_part{s_idx + 1}.jpg"
            canvas.save(sp, quality=90)
            sheets.append(str(sp))

    res = {"src": args.src, "fps": args.fps, "frames": len(frames), "sheets": sheets}
    pathlib.Path(args.output).write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(f"Wrote {len(sheets)} sheet(s) ({len(frames)} frames @ {args.fps} fps) -> {out_dir}")

if __name__ == "__main__":
    main()
