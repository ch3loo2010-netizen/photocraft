---
description: Build a single contact-sheet image from a folder of photos
argument-hint: <folder> [output.jpg] [cols]
allowed-tools: Bash(python3:*)
---
Make a contact sheet using `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/photocraft.py" contact` with `--labels`. Arguments: $ARGUMENTS. Default output `photocraft-out/contact-sheet.jpg`. Tell the user where the file is and how many images it contains.
