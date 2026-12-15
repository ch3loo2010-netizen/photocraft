---
description: Check that PhotoCraft's MCP server is installed and connected, and explain how to fix it if not
---
Check the PhotoCraft setup for this plugin and report it as a short checklist. Detect the OS first. On Windows, use PowerShell syntax in every instruction you give.

1. **Is the CLI there?** If `PHOTOCRAFT_CLI` is set, check that the file it names exists. Otherwise look for `photocraft-cli` on PATH (`command -v photocraft-cli`, or `Get-Command photocraft-cli` on Windows).
   - Windows MSI default: `%LOCALAPPDATA%\Programs\ArtCraft\PhotoCraft\photocraft-cli.exe`. All-users install: `C:\Program Files\ArtCraft\PhotoCraft\photocraft-cli.exe`.
   - Linux packages: `/usr/bin/photocraft-cli`. Cargo: `~/.cargo/bin/photocraft-cli`.
2. **Is the server connected?** Check whether the `photocraft` MCP tools (`command_list`, `doc_open`, …) are available in this session. If yes, smoke-test with `command_list {"compact": true, "filter": "auto"}`.
3. **Which folders?** Show the read root (`PHOTOCRAFT_READ_ROOT`, default: this project folder) and the write root (`PHOTOCRAFT_WRITE_ROOT`, default: the same folder). Exports go into `photocraft-out/` inside the write root.

## Fixes

**CLI not installed:**
- Windows: install the PhotoCraft MSI from https://github.com/storytold/photocraft/releases.
- Linux: install the `.deb` or `.rpm` release.
- macOS: unzip the `photocraft-cli-<version>-macos-<arch>.zip` release asset onto PATH.
- Any OS with Rust: `cargo install --git https://github.com/storytold/photocraft photocraft-cli --locked`.

**CLI installed but not on PATH** (the Windows MSI always is like this): set `PHOTOCRAFT_CLI` once.
- Windows (PowerShell): `[Environment]::SetEnvironmentVariable("PHOTOCRAFT_CLI", "$env:LOCALAPPDATA\Programs\ArtCraft\PhotoCraft\photocraft-cli.exe", "User")`
- macOS/Linux: add `export PHOTOCRAFT_CLI=/path/to/photocraft-cli` to your shell profile.

Alternatively, put `"env": {"PHOTOCRAFT_CLI": "..."}` in `~/.claude/settings.json`. In JSON, Windows paths need doubled backslashes.

**Using a different picture folder:** set `PHOTOCRAFT_READ_ROOT` and `PHOTOCRAFT_WRITE_ROOT` the same way, to absolute paths of folders that already exist.

After any change, fully quit and reopen Claude Code (on Windows also open a new terminal so it sees new environment variables), then run `/photocraft:setup` again.
