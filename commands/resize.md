---
description: Resize images to fit a bounding box (e.g. 1920x1080) or by a scale factor
argument-hint: <files or folder> <WxH | scale like 0.5> [output dir]
allowed-tools: Bash(python3:*)
---
Resize images using the photocraft skill. Arguments: $ARGUMENTS

Interpret a value like `1920x1080` or `1200` as `--max`, and a decimal like `0.5` or `50%` as `--scale`. Default output directory is `photocraft-out/` unless one is given. Run the script, then report new dimensions and the size change per file.
