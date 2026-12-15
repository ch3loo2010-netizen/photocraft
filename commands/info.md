---
description: Show dimensions, format, camera and GPS info for images
argument-hint: <files or folder>
allowed-tools: Bash(python3:*)
---
Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/photocraft.py" info $ARGUMENTS` and present the result as a compact table (file, WxH, format, size in KB/MB, camera, GPS yes/no). Flag any images that contain GPS location.
