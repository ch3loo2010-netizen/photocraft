---
description: Convert images or PSD/.pcraft documents to another format with PhotoCraft (PNG, JPEG, WebP, TIFF, PSD, PDF, per-layer files)
argument-hint: <file or folder> <format> [quality] [--layers]
---
Use the photocraft MCP tools to convert: $ARGUMENTS

For each input file:
1. Open it with `doc_open`.
2. Create `photocraft-out/` first if it is missing (PhotoCraft does not create folders). Then export with `doc_export {path: "photocraft-out/<name>.<format>", quality}`. With `--layers`, use `doc_export_layers {dir: "photocraft-out/<name>-layers", format}` instead.
3. Close it with `doc_close`.

Report a table of input, output and any errors. Never write outside the write root, and never overwrite the input files.
