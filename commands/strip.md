---
description: Remove EXIF, GPS and other metadata from images before sharing
argument-hint: <files or folder> [--in-place]
allowed-tools: Bash(python3:*)
---
First run `info` on $ARGUMENTS and note which files contain GPS or camera data. Then run `strip` on them (output to `photocraft-out/` unless `--in-place` was given), and re-run `info` on the outputs to confirm the metadata is gone.
