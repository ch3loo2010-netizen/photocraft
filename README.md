# photocraft: Claude Code plugin for PhotoCraft

> **Unofficial.** This plugin is a community integration. It is not made, sponsored or endorsed by the PhotoCraft developers. PhotoCraft itself lives at <https://github.com/storytold/photocraft> (MIT/Apache-2.0).

This plugin lets Claude Code edit images in [PhotoCraft](https://github.com/storytold/photocraft), the open-source layered image editor. It uses PhotoCraft's own MCP server (`photocraft-cli mcp --headless`), so Claude works with the real engine: adjustments, filters, selections, layers, smart objects, and PSD and `.pcraft` files.

## Install

**1. Install PhotoCraft** so you have `photocraft-cli`:

| OS | How |
|---|---|
| Windows | Install the MSI from the [PhotoCraft releases](https://github.com/storytold/photocraft/releases). The CLI goes to `%LOCALAPPDATA%\Programs\ArtCraft\PhotoCraft\photocraft-cli.exe`. |
| Linux | Install the `.deb`/`.rpm` release, which provides `/usr/bin/photocraft-cli`. |
| macOS | Unzip the `photocraft-cli-<version>-macos-<arch>.zip` release asset onto your `PATH`. |
| From source | `cargo install --git https://github.com/storytold/photocraft photocraft-cli --locked` |

**2. Windows only: tell the plugin where the CLI is.** The MSI does not put it on `PATH`. Run this once in PowerShell, then open a new terminal:

```powershell
[Environment]::SetEnvironmentVariable("PHOTOCRAFT_CLI", "$env:LOCALAPPDATA\Programs\ArtCraft\PhotoCraft\photocraft-cli.exe", "User")
```

**3. Install the plugin** from inside Claude Code:

```
/plugin marketplace add ch3loo2010-netizen/photocraft
/plugin install photocraft@photocraft-marketplace
```

Restart Claude Code in the folder with your pictures, then run `/photocraft:setup` to check that everything works.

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

| Setting | Default | Override (environment variable) |
|---|---|---|
| Folder PhotoCraft may open files from | The folder Claude Code was started in | `PHOTOCRAFT_READ_ROOT` |
| Folder PhotoCraft may save into | The same folder | `PHOTOCRAFT_WRITE_ROOT` |
| CLI binary | `photocraft-cli` on `PATH` | `PHOTOCRAFT_CLI` |

PhotoCraft enforces these folders itself and cannot touch anything outside them. Claude exports results into `photocraft-out/` and never reuses an original's file name. To keep outputs completely separate, point `PHOTOCRAFT_WRITE_ROOT` at another folder that already exists. Override paths must be absolute. You can set the variables in your system or shell, or in the `env` block of `~/.claude/settings.json`.

The plugin starts `photocraft-cli` directly, with no shell script, so it works the same on Windows, macOS and Linux.

## Layout

```
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   lets this repo be added as a marketplace
.mcp.json                         starts photocraft-cli mcp --headless (cross-platform)
skills/photocraft/SKILL.md        how Claude should drive PhotoCraft
commands/                         /photocraft:setup, edit, batch, export
agents/photocraft-batch.md        batch-processing sub-agent
```

## License

MIT for this plugin. PhotoCraft is licensed separately by its authors.
