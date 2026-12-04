#!/usr/bin/env python3
"""Crop a screenshot and draw red arrows / outlines for an SOP step.

Subcommands
-----------
grid SRC OUT [--step 100]
    Write a copy of SRC with a labelled pixel grid, so you can read coordinates
    for the crop, arrows and boxes. The grid copy is for you only; never link it.

annotate SRC OUT --crop X,Y,W,H [--arrow X1,Y1,X2,Y2 ...] [--box X,Y,W,H ...]
    All coordinates are SRC pixels (read them off the grid copy). An arrow runs
    from its tail (X1,Y1) to its head (X2,Y2): put the head on the control.
    Omit --crop to keep the full image.

manifest MANIFEST.json [--src-dir DIR] [--out-dir DIR]
    Re-render every figure in a manifest, e.g. after recapturing a screen:
      {"no-show": {"src": "eoc-outcomes.png", "crop": [317,119,646,534],
                   "arrows": [[630,445,451,446]], "boxes": [[342,428,125,38]]}}
    Output files are <out-dir>/<name>.png. src-dir defaults to the manifest's
    folder; out-dir defaults to its parent (assets/raw/manifest.json -> assets/).

Options for annotate/manifest: --width N (stroke px in source pixels; default
scales with image width), --color "#ed2525".

The source image is never modified. Needs Pillow (python3 -m pip install pillow).
"""
import argparse
import json
import math
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:  # pragma: no cover
    sys.exit("Pillow is required: python3 -m pip install pillow")

SUPERSAMPLE = 3
DEFAULT_COLOR = "#ed2525"


def parse_ints(text, n, what):
    parts = [p.strip() for p in str(text).split(",")]
    if len(parts) != n:
        raise argparse.ArgumentTypeError("%s needs %d comma-separated numbers, got %r" % (what, n, text))
    try:
        return [int(round(float(p))) for p in parts]
    except ValueError:
        raise argparse.ArgumentTypeError("%s must be numbers, got %r" % (what, text))


def hex_to_rgba(color):
    c = color.lstrip("#")
    if len(c) != 6:
        raise argparse.ArgumentTypeError("color must look like #ed2525")
    return (int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16), 255)


def load_font(size):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:  # Pillow < 10.1
        return ImageFont.load_default()


def make_grid(src, out, step):
    img = Image.open(src).convert("RGB")
    w, h = img.size
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    font = load_font(max(11, step // 8))
    for x in range(0, w, step):
        major = (x // step) % 5 == 0
        d.line([(x, 0), (x, h)], fill=(0, 120, 255, 170 if major else 90), width=2 if major else 1)
    for y in range(0, h, step):
        major = (y // step) % 5 == 0
        d.line([(0, y), (w, y)], fill=(0, 120, 255, 170 if major else 90), width=2 if major else 1)
    for x in range(0, w, step):
        for y in range(0, h, step):
            label = "%d,%d" % (x, y)
            bbox = d.textbbox((x + 3, y + 2), label, font=font)
            d.rectangle(bbox, fill=(255, 255, 255, 150))
            d.text((x + 3, y + 2), label, fill=(0, 60, 200, 255), font=font)
    Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB").save(out)
    print("grid: %s (%dx%d, every %dpx) -> %s" % (src, w, h, step, out))


def default_width(img_w):
    # 3.5px on a 1280px-wide capture (reads well at doc width); scales up for retina captures.
    return max(3.5, img_w / 365.0)


def draw_arrow(d, x1, y1, x2, y2, width, color):
    ang = math.atan2(y2 - y1, x2 - x1)
    head = width * 4.2
    spread = math.radians(30)
    # Stop the shaft a little short of the tip so the point stays sharp.
    sx2 = x2 - math.cos(ang) * width * 0.9
    sy2 = y2 - math.sin(ang) * width * 0.9
    d.line([(x1, y1), (sx2, sy2)], fill=color, width=int(width))
    r = width / 2.0
    d.ellipse([x1 - r, y1 - r, x1 + r, y1 + r], fill=color)
    for side in (-1, 1):
        a = ang + math.pi + side * spread
        hx, hy = x2 + math.cos(a) * head, y2 + math.sin(a) * head
        d.line([(x2, y2), (hx, hy)], fill=color, width=int(width))
        d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=color)
    d.ellipse([x2 - r, y2 - r, x2 + r, y2 + r], fill=color)


def render(src, out, crop=None, arrows=(), boxes=(), width=None, color=DEFAULT_COLOR):
    img = Image.open(src).convert("RGBA")
    W, H = img.size
    if crop:
        cx, cy, cw, ch = crop
        if cx < 0 or cy < 0 or cx + cw > W or cy + ch > H or cw <= 0 or ch <= 0:
            sys.exit("crop %s is outside the %dx%d source %s" % (crop, W, H, src))
    else:
        cx, cy, cw, ch = 0, 0, W, H
    base = img.crop((cx, cy, cx + cw, cy + ch))
    stroke = float(width or default_width(W))
    rgba = hex_to_rgba(color)

    def inside(x, y):
        return cx <= x <= cx + cw and cy <= y <= cy + ch

    s = SUPERSAMPLE
    overlay = Image.new("RGBA", (cw * s, ch * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    for a in arrows:
        x1, y1, x2, y2 = a
        if not inside(x2, y2):
            print("warning: arrow head %s is outside the crop; it will be cut off" % ((x2, y2),), file=sys.stderr)
        draw_arrow(d, (x1 - cx) * s, (y1 - cy) * s, (x2 - cx) * s, (y2 - cy) * s, stroke * s, rgba)
    for b in boxes:
        bx, by, bw, bh = b
        if not (inside(bx, by) and inside(bx + bw, by + bh)):
            print("warning: box %s extends outside the crop" % (b,), file=sys.stderr)
        rect = [(bx - cx) * s, (by - cy) * s, (bx + bw - cx) * s, (by + bh - cy) * s]
        d.rounded_rectangle(rect, radius=3 * s, outline=rgba, width=int(stroke * s))
    overlay = overlay.resize((cw, ch), Image.LANCZOS)
    result = Image.alpha_composite(base, overlay).convert("RGB")
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    result.save(out)
    print("annotated: %s crop=%s arrows=%d boxes=%d -> %s (%dx%d)"
          % (src, [cx, cy, cw, ch], len(arrows), len(boxes), out, cw, ch))


def run_manifest(path, src_dir, out_dir, width, color):
    mpath = Path(path)
    data = json.loads(mpath.read_text())
    src_dir = Path(src_dir) if src_dir else mpath.parent
    out_dir = Path(out_dir) if out_dir else mpath.parent.parent
    for name, fig in data.items():
        render(src_dir / fig["src"], out_dir / ("%s.png" % name), fig.get("crop"),
               fig.get("arrows", []), fig.get("boxes", []), fig.get("width", width), fig.get("color", color))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd")
    sub.required = True

    g = sub.add_parser("grid", help="write a gridded copy to read coordinates from")
    g.add_argument("src")
    g.add_argument("out")
    g.add_argument("--step", type=int, default=100)

    a = sub.add_parser("annotate", help="crop and draw arrows/boxes")
    a.add_argument("src")
    a.add_argument("out")
    a.add_argument("--crop", type=lambda t: parse_ints(t, 4, "--crop"))
    a.add_argument("--arrow", action="append", default=[], type=lambda t: parse_ints(t, 4, "--arrow"))
    a.add_argument("--box", action="append", default=[], type=lambda t: parse_ints(t, 4, "--box"))
    a.add_argument("--width", type=float)
    a.add_argument("--color", default=DEFAULT_COLOR)

    m = sub.add_parser("manifest", help="re-render all figures from a manifest JSON")
    m.add_argument("manifest")
    m.add_argument("--src-dir")
    m.add_argument("--out-dir")
    m.add_argument("--width", type=float)
    m.add_argument("--color", default=DEFAULT_COLOR)

    args = p.parse_args()
    if args.cmd == "grid":
        make_grid(args.src, args.out, args.step)
    elif args.cmd == "annotate":
        if not args.arrow and not args.box:
            print("warning: no --arrow or --box given; output is a plain crop", file=sys.stderr)
        render(args.src, args.out, args.crop, args.arrow, args.box, args.width, args.color)
    else:
        run_manifest(args.manifest, args.src_dir, args.out_dir, args.width, args.color)


if __name__ == "__main__":
    main()
