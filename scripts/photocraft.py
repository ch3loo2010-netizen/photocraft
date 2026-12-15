#!/usr/bin/env python3
"""photocraft - small, safe image operations for Claude Code.

Every write command takes inputs (files or directories) and writes to --out,
never overwriting the originals unless --in-place is given.

Commands:
  info       Print dimensions, format, mode, size and key EXIF fields
  resize     Fit within --max WxH (keeps aspect ratio) or scale by --scale
  convert    Change format (--to jpg|png|webp|avif|gif|tiff)
  optimize   Re-encode smaller (--quality), optionally capping --max-dim
  strip      Remove EXIF/GPS and other metadata
  thumbs     Square-cropped thumbnails (--size)
  contact    Build a contact sheet / grid image from many inputs
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

try:
    from PIL import Image, ImageOps, ExifTags, ImageDraw
except ImportError:  # pragma: no cover
    sys.exit("photocraft needs Pillow: pip install Pillow")

EXTS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".tif", ".tiff", ".bmp", ".avif", ".heic"}
FORMAT_FOR = {"jpg": "JPEG", "jpeg": "JPEG", "png": "PNG", "webp": "WEBP", "avif": "AVIF",
              "gif": "GIF", "tif": "TIFF", "tiff": "TIFF", "bmp": "BMP"}


def collect(paths: list[str], recursive: bool) -> list[Path]:
    out: list[Path] = []
    for p in map(Path, paths):
        if p.is_dir():
            it = p.rglob("*") if recursive else p.iterdir()
            out += sorted(f for f in it if f.is_file() and f.suffix.lower() in EXTS)
        elif p.is_file():
            out.append(p)
        else:
            print(f"skip: {p} not found", file=sys.stderr)
    return out


def open_img(path: Path) -> Image.Image:
    img = Image.open(path)
    return ImageOps.exif_transpose(img)  # honour camera rotation


def dest(src: Path, args, suffix: str | None = None) -> Path:
    if getattr(args, "in_place", False):
        d = src.parent
    else:
        d = Path(args.out)
        d.mkdir(parents=True, exist_ok=True)
    name = src.stem + (suffix or src.suffix.lower())
    return d / name


def save(img: Image.Image, path: Path, quality: int = 85, keep_exif: bytes | None = None) -> None:
    fmt = FORMAT_FOR.get(path.suffix.lower().lstrip("."), None)
    if fmt is None:
        raise SystemExit(f"unsupported output format: {path.suffix}")
    if fmt == "JPEG" and img.mode not in ("RGB", "L"):
        img = img.convert("RGB")
    kw: dict = {}
    if fmt in ("JPEG", "WEBP", "AVIF"):
        kw["quality"] = quality
    if fmt == "JPEG":
        kw.update(optimize=True, progressive=True)
    if fmt == "PNG":
        kw["optimize"] = True
    if keep_exif:
        kw["exif"] = keep_exif
    img.save(path, fmt, **kw)


def report(src: Path, dst: Path) -> dict:
    a, b = src.stat().st_size, dst.stat().st_size
    return {"src": str(src), "dst": str(dst), "before": a, "after": b,
            "saved_pct": round(100 * (a - b) / a, 1) if a else 0}


def parse_wh(s: str) -> tuple[int, int]:
    w, _, h = s.lower().partition("x")
    return int(w), int(h or w)


# ---------------------------------------------------------------- commands
def cmd_info(args) -> list[dict]:
    rows = []
    tags = {v: k for k, v in ExifTags.TAGS.items()}
    for f in collect(args.inputs, args.recursive):
        with Image.open(f) as img:
            exif = img.getexif()
            row = {"file": str(f), "format": img.format, "mode": img.mode,
                   "width": img.width, "height": img.height, "bytes": f.stat().st_size}
            for k in ("Make", "Model", "DateTime", "Orientation", "Software"):
                if tags.get(k) in exif:
                    row[k.lower()] = str(exif[tags[k]])
            row["has_gps"] = 0x8825 in exif
        rows.append(row)
    return rows


def cmd_resize(args) -> list[dict]:
    rows = []
    for f in collect(args.inputs, args.recursive):
        img = open_img(f)
        if args.scale:
            size = (max(1, round(img.width * args.scale)), max(1, round(img.height * args.scale)))
            img = img.resize(size, Image.LANCZOS)
        else:
            img.thumbnail(parse_wh(args.max), Image.LANCZOS)
        d = dest(f, args)
        save(img, d, args.quality)
        rows.append(report(f, d) | {"size": f"{img.width}x{img.height}"})
    return rows


def cmd_convert(args) -> list[dict]:
    rows = []
    ext = "." + args.to.lower().replace("jpeg", "jpg")
    for f in collect(args.inputs, args.recursive):
        d = dest(f, args, ext)
        save(open_img(f), d, args.quality)
        rows.append(report(f, d))
    return rows


def cmd_optimize(args) -> list[dict]:
    rows = []
    for f in collect(args.inputs, args.recursive):
        img = open_img(f)
        if args.max_dim:
            img.thumbnail((args.max_dim, args.max_dim), Image.LANCZOS)
        d = dest(f, args, "." + args.to if args.to else None)
        save(img, d, args.quality)
        rows.append(report(f, d))
    return rows


def cmd_strip(args) -> list[dict]:
    rows = []
    for f in collect(args.inputs, args.recursive):
        img = open_img(f)
        # Copy pixels only into a fresh image: no EXIF, GPS, XMP or text chunks survive.
        clean = Image.new(img.mode, img.size)
        if img.mode == "P" and img.getpalette():
            clean.putpalette(img.getpalette())
        clean.paste(img)
        d = dest(f, args)
        save(clean, d, args.quality)
        rows.append(report(f, d))
    return rows


def cmd_thumbs(args) -> list[dict]:
    rows = []
    for f in collect(args.inputs, args.recursive):
        img = ImageOps.fit(open_img(f), (args.size, args.size), Image.LANCZOS)
        d = dest(f, args)
        save(img, d, args.quality)
        rows.append(report(f, d))
    return rows


def cmd_contact(args) -> list[dict]:
    files = collect(args.inputs, args.recursive)
    if not files:
        raise SystemExit("no images found")
    cols = args.cols or math.ceil(math.sqrt(len(files)))
    rows_n = math.ceil(len(files) / cols)
    cell, pad, label = args.cell, 8, 18 if args.labels else 0
    sheet = Image.new("RGB", (cols * (cell + pad) + pad, rows_n * (cell + pad + label) + pad), "white")
    draw = ImageDraw.Draw(sheet)
    for i, f in enumerate(files):
        img = open_img(f).convert("RGB")
        img.thumbnail((cell, cell), Image.LANCZOS)
        x = pad + (i % cols) * (cell + pad)
        y = pad + (i // cols) * (cell + pad + label)
        sheet.paste(img, (x + (cell - img.width) // 2, y + (cell - img.height) // 2))
        if label:
            draw.text((x, y + cell + 2), f.name[:cell // 7], fill="black")
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    save(sheet, out, args.quality)
    return [{"dst": str(out), "images": len(files), "grid": f"{cols}x{rows_n}"}]


# ---------------------------------------------------------------- cli
def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(prog="photocraft", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, fn, write=True):
        sp = sub.add_parser(name)
        sp.add_argument("inputs", nargs="+", help="files or directories")
        sp.add_argument("-r", "--recursive", action="store_true")
        if write:
            sp.add_argument("-o", "--out", default="photocraft-out", help="output directory")
            sp.add_argument("--in-place", action="store_true", help="write next to originals")
            sp.add_argument("-q", "--quality", type=int, default=85)
        sp.set_defaults(fn=fn)
        return sp

    add("info", cmd_info, write=False)
    sp = add("resize", cmd_resize)
    g = sp.add_mutually_exclusive_group(required=True)
    g.add_argument("--max", help="bounding box, e.g. 1920x1080 or 1200")
    g.add_argument("--scale", type=float, help="factor, e.g. 0.5")
    sp = add("convert", cmd_convert)
    sp.add_argument("--to", required=True, choices=sorted(FORMAT_FOR))
    sp = add("optimize", cmd_optimize)
    sp.add_argument("--max-dim", type=int, help="cap longest side in px")
    sp.add_argument("--to", choices=sorted(FORMAT_FOR), help="also change format")
    add("strip", cmd_strip)
    sp = add("thumbs", cmd_thumbs)
    sp.add_argument("--size", type=int, default=256)
    sp = add("contact", cmd_contact)
    sp.add_argument("--output", default="photocraft-out/contact-sheet.jpg")
    sp.add_argument("--cols", type=int)
    sp.add_argument("--cell", type=int, default=240)
    sp.add_argument("--labels", action="store_true")

    args = p.parse_args(argv)
    print(json.dumps(args.fn(args), indent=2))


if __name__ == "__main__":
    main()
