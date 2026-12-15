---
description: Check that PhotoCraft's MCP server is installed and reachable, and explain how to fix it if not
allowed-tools: Bash(command -v:*), Bash(photocraft-cli --version:*), Bash(ls:*)
---
Check the PhotoCraft setup for this plugin and report the result in a short checklist:

1. Is `photocraft-cli` available? Check `$PHOTOCRAFT_CLI`, then `command -v photocraft-cli`, then `~/.cargo/bin/photocraft-cli` and `/usr/bin/photocraft-cli`. Show the version with `photocraft-cli --version` if found.
2. Are the `photocraft` MCP tools (`command_list`, `doc_open`, …) available in this session? If yes, call `command_list {"compact": true, "filter": "auto"}` as a smoke test.
3. Folders: the read root is `$PHOTOCRAFT_READ_ROOT` or the current project folder. The write root is `$PHOTOCRAFT_WRITE_ROOT` or `<read root>/photocraft-out`.

If the CLI is missing, give the install option that fits this OS:
- Linux: install the PhotoCraft `.deb`/`.rpm` release, which provides `/usr/bin/photocraft-cli`.
- macOS: unzip the `photocraft-cli-<version>-macos-<arch>.zip` release asset onto your PATH.
- Windows: the MSI installs `%LOCALAPPDATA%\Programs\ArtCraft\PhotoCraft\photocraft-cli.exe`. This plugin's launcher is a bash script, so on Windows register the server by hand instead: `claude mcp add photocraft -- "<path>\photocraft-cli.exe" mcp --headless --automation-read-root <dir> --automation-write-root <dir>`.
- From source (any OS, needs Rust): `cargo install --git https://github.com/storytold/photocraft photocraft-cli --locked`.

After installing, the user must restart Claude Code (or run `/mcp` to reconnect) so the server starts.
