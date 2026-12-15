#!/usr/bin/env bash
# Starts PhotoCraft's own MCP server (`photocraft-cli mcp --headless`) for Claude Code.
#
# stdout is reserved for MCP protocol messages: everything else goes to stderr.
#
# Configuration (all optional, set in your shell or Claude Code settings "env"):
#   PHOTOCRAFT_CLI          absolute path to photocraft-cli (default: found on PATH or
#                           in the usual install locations)
#   PHOTOCRAFT_READ_ROOT    folder PhotoCraft may open files from
#                           (default: the folder Claude Code was started in)
#   PHOTOCRAFT_WRITE_ROOT   folder PhotoCraft may save/export into
#                           (default: <read root>/photocraft-out, created if missing)
#   PHOTOCRAFT_EXTRA_READ_ROOTS  more read folders, separated by ':'
set -euo pipefail

err() { printf 'photocraft plugin: %s\n' "$*" >&2; }

find_cli() {
  if [[ -n "${PHOTOCRAFT_CLI:-}" ]]; then
    [[ -x "$PHOTOCRAFT_CLI" ]] && { printf '%s' "$PHOTOCRAFT_CLI"; return 0; }
    err "PHOTOCRAFT_CLI is set to '$PHOTOCRAFT_CLI' but that is not an executable file."
    return 1
  fi
  if command -v photocraft-cli >/dev/null 2>&1; then
    command -v photocraft-cli; return 0
  fi
  local c
  for c in "${CARGO_HOME:-$HOME/.cargo}/bin/photocraft-cli" \
           /usr/bin/photocraft-cli /usr/local/bin/photocraft-cli \
           /opt/homebrew/bin/photocraft-cli "$HOME/.local/bin/photocraft-cli"; do
    [[ -x "$c" ]] && { printf '%s' "$c"; return 0; }
  done
  err "photocraft-cli not found."
  err "Install PhotoCraft (Linux .deb/.rpm ship /usr/bin/photocraft-cli; macOS: the"
  err "photocraft-cli-<version>-macos-<arch>.zip release asset), or build it:"
  err "  cargo install --git https://github.com/storytold/photocraft photocraft-cli --locked"
  err "Then restart Claude Code, or set PHOTOCRAFT_CLI to the binary's absolute path."
  return 1
}

abs_dir() { (cd "$1" 2>/dev/null && pwd -P); }

CLI=$(find_cli) || exit 1

READ_ROOT=${PHOTOCRAFT_READ_ROOT:-${CLAUDE_PROJECT_DIR:-$PWD}}
READ_ROOT=$(abs_dir "$READ_ROOT") || { err "read root '$READ_ROOT' is not a folder."; exit 1; }

WRITE_ROOT=${PHOTOCRAFT_WRITE_ROOT:-$READ_ROOT/photocraft-out}
mkdir -p "$WRITE_ROOT" || { err "cannot create write root '$WRITE_ROOT'."; exit 1; }
WRITE_ROOT=$(abs_dir "$WRITE_ROOT")

args=(mcp --headless --automation-read-root "$READ_ROOT")
# Make the write root readable too (so exports can be reopened) when it lies outside the read root.
[[ "$WRITE_ROOT/" != "$READ_ROOT/"* ]] && args+=(--automation-read-root "$WRITE_ROOT")
if [[ -n "${PHOTOCRAFT_EXTRA_READ_ROOTS:-}" ]]; then
  IFS=':' read -r -a extra <<<"$PHOTOCRAFT_EXTRA_READ_ROOTS"
  for d in "${extra[@]}"; do
    [[ -z "$d" ]] && continue
    d_abs=$(abs_dir "$d") || { err "extra read root '$d' is not a folder."; exit 1; }
    args+=(--automation-read-root "$d_abs")
  done
fi
args+=(--automation-write-root "$WRITE_ROOT")

err "using $CLI; read root: $READ_ROOT; write root: $WRITE_ROOT"
exec "$CLI" "${args[@]}"
