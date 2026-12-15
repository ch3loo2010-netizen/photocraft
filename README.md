# photocraft

A Claude Code plugin for everyday image work: inspect, resize, convert, optimize, strip metadata, thumbnails and contact sheets. Uses [Pillow](https://python-pillow.org).

## Install

```bash
pip install Pillow
```

From inside Claude Code:

```
/plugin marketplace add /path/to/photocraft
/plugin install photocraft@photocraft-marketplace
```

(Or push this folder to GitHub and use `/plugin marketplace add <owner>/<repo>`.)

## What's included

| Piece | Name | What it does |
|---|---|---|
| Skill | `photocraft` | Claude uses it automatically for any image request ("make these photos web-ready") |
| Command | `/photocraft:info` | Dimensions, format, camera, GPS flag |
| Command | `/photocraft:resize` | `/photocraft:resize ./pics 1920x1080` |
| Command | `/photocraft:optimize` | Compress, optional WebP and max dimension |
| Command | `/photocraft:strip` | Remove EXIF/GPS before sharing |
| Command | `/photocraft:contact-sheet` | Grid image of a folder |
| Agent | `photo-batch` | Multi-step or large batch jobs |

Originals are never overwritten unless you ask for `--in-place`; output goes to `photocraft-out/`.

## Script usage (standalone)

```bash
python3 scripts/photocraft.py --help
python3 scripts/photocraft.py optimize ./photos -r --to webp -q 80 --max-dim 2048
```

## Layout

```
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   lets this folder act as its own marketplace
skills/photocraft/SKILL.md
commands/*.md
agents/photo-batch.md
scripts/photocraft.py
```
