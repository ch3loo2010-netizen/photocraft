---
name: photocraft
description: Inspect and edit image files (JPG, PNG, WebP, AVIF, GIF, TIFF) — resize, convert formats, compress/optimize for the web, strip EXIF/GPS metadata, make thumbnails or a contact sheet. Use when the user asks to do anything with photos or images on disk, including batches of files or whole folders.
---

# photocraft

Run the bundled script for every image operation instead of writing ad-hoc code:

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/photocraft.py" <command> <files-or-dirs> [options]
```

It prints a JSON report (sizes before/after, dimensions) — summarise it for the user as a short table.

## Commands

| Command | Use for | Key options |
|---|---|---|
| `info` | Dimensions, format, camera, whether GPS is embedded | `-r` recurse |
| `resize` | Fit within a box or scale | `--max 1920x1080` or `--scale 0.5` |
| `convert` | Change format | `--to webp` (jpg, png, webp, avif, gif, tiff, bmp) |
| `optimize` | Smaller files for web/email | `-q 80`, `--max-dim 2048`, `--to webp` |
| `strip` | Remove all metadata (EXIF, GPS, XMP) | — |
| `thumbs` | Square, center-cropped thumbnails | `--size 256` |
| `contact` | One grid image of many photos | `--output sheet.jpg --cols 4 --cell 240 --labels` |

Common options on write commands: `-o DIR` (default `photocraft-out/`), `-q QUALITY` (default 85), `-r`, `--in-place`.

## Rules

1. **Never overwrite originals by default.** Write to `-o` and only use `--in-place` when the user explicitly asks to replace the files.
2. Run `info` first when you don't know what you're working with (size, format, count).
3. Camera rotation (EXIF Orientation) is applied automatically, so outputs look upright.
4. Output files from `resize`/`convert`/`optimize`/`thumbs` do not carry EXIF over. Mention this if the user might want to keep capture dates.
5. Before sharing photos publicly, suggest `strip` when `info` reports `has_gps: true`.
6. If Pillow is missing, install it with `pip install Pillow` (ask first if the environment is not a sandbox).
7. For edits the script doesn't cover (crop to box, rotate, watermark, colour adjustments), write a short Pillow snippet following the same rules: output to a separate folder and apply `ImageOps.exif_transpose`.
