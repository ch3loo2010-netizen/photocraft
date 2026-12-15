---
description: Compress images for the web (smaller files, optional WebP and max dimension)
argument-hint: <files or folder> [quality] [--to webp] [--max-dim 2048]
allowed-tools: Bash(python3:*)
---
Optimize images using the photocraft skill. Arguments: $ARGUMENTS

Defaults if not specified: quality 82, `--max-dim 2560`, keep the original format. Write to `photocraft-out/`. Report total bytes before/after and the percentage saved, and point out any file that got larger (then suggest a lower quality or WebP).
