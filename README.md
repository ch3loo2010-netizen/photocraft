# photocraft: Claude Code plugin for PhotoCraft

> **Unofficial.** This plugin is a community integration. It is not made, sponsored or endorsed by the PhotoCraft developers. PhotoCraft itself lives at <https://github.com/storytold/photocraft> (MIT/Apache-2.0).

This plugin lets Claude Code edit images in [PhotoCraft](https://github.com/storytold/photocraft), the open-source layered image editor. It uses PhotoCraft's own MCP server (`photocraft-cli mcp --headless`), so Claude works with the real engine: adjustments, filters, selections, layers, smart objects, and PSD and `.pcraft` files.

## Requirements

You need `photocraft-cli` installed:

| OS | How |
|---|---|
| Linux | The PhotoCraft `.deb`/`.rpm` release installs `/usr/bin/photocraft-cli` |
| macOS | Unzip the `photocraft-cli-<version>-macos-<arch>.zip` release asset onto your `PATH` |
| From source | `cargo install --git https://github.com/storytold/photocraft photocraft-cli --locked` |
| Windows | See [Windows](#windows) |

## Install

From inside Claude Code:

```
/plugin marketplace add ch3loo2010-netizen/photocraft
/plugin install photocraft@photocraft-marketplace
```

Then restart Claude Code and run `/photocraft:setup` to check that everything works.

## Usage

Ask in plain language ("make `photos/beach.jpg` warmer and sharpen it a bit"), or use a command:

| Command | Example |
|---|---|
| `/photocraft:setup` | Checks the CLI and MCP connection and explains how to fix problems |
| `/photocraft:edit` | `/photocraft:edit photos/portrait.jpg soften skin slightly, brighten shadows, crop 4:5` |
| `/photocraft:batch` | `/photocraft:batch shoot/ auto tone, resize to 2048px, export jpg q85` |
| `/photocraft:export` | `/photocraft:export designs/poster.psd png` or `… --layers` |

The `photocraft` skill teaches Claude the safe workflow: open, preview, find commands with `command_list`, edit, preview again, then export. The `photocraft-batch` agent handles folders of images.

## Where files go

| Folder | Default | Override |
|---|---|---|
| Read root (files Claude may open) | The folder Claude Code was started in | `PHOTOCRAFT_READ_ROOT` |
| Extra read folders | — | `PHOTOCRAFT_EXTRA_READ_ROOTS=/a:/b` |
| Write root (all saves and exports) | `<read root>/photocraft-out` | `PHOTOCRAFT_WRITE_ROOT` |
| CLI binary | Found on `PATH` or in standard install paths | `PHOTOCRAFT_CLI` |

PhotoCraft enforces these folders itself. With the write root kept separate, your original files are never overwritten. You can set these variables in your shell or in the `env` block of Claude Code's `settings.json`.

## Windows

The bundled launcher is a bash script. On Windows, register the server directly instead (the skill and commands still work):

```powershell
claude mcp add photocraft -- "$env:LOCALAPPDATA\Programs\ArtCraft\PhotoCraft\photocraft-cli.exe" mcp --headless --automation-read-root C:\path\to\photos --automation-write-root C:\path\to\photos\photocraft-out
```

## Layout

```
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   lets this repo be added as a marketplace
.mcp.json                         registers the PhotoCraft MCP server
scripts/photocraft-mcp.sh         launcher: finds photocraft-cli, sets read/write roots
skills/photocraft/SKILL.md        how Claude should drive PhotoCraft
commands/                         /photocraft:setup, edit, batch, export
agents/photocraft-batch.md        batch-processing sub-agent
```

## License

MIT for this plugin. PhotoCraft is licensed separately by its authors.
