---
description: Convert images or PSD/.pcraft documents to another format with PhotoCraft (PNG, JPEG, WebP, TIFF, PSD, PDF, per-layer files)
argument-hint: <file or folder> <format> [quality] [--layers]
---
Use the photocraft MCP tools to convert: $ARGUMENTS

For each input file:
1. Open it with `doc_open`.
2. Export it with `doc_export {path: "<name>.<format>", quality}` into the write root. With `--layers`, use `doc_export_layers {dir: "<name>-layers", format}` instead.
3. Close it with `doc_close`.

Report a table of input, output and any errors. Never write outside the write root, and never overwrite the input files.
