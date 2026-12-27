#!/usr/bin/env bash
set -euo pipefail

# AgentSkills one-line installer for macOS / Linux.
# Usage examples:
#   bash scripts/install.sh --list
#   bash scripts/install.sh --category manuscript
#   bash scripts/install.sh blind-check table-forge --agent claude
#   curl -fsSL https://raw.githubusercontent.com/liujunnbb-star/AgentSkills/main/scripts/install.sh | bash -s -- --category manuscript

PYTHON_BIN=""
for candidate in python3 python; do
  if command -v "$candidate" >/dev/null 2>&1; then
    PYTHON_BIN="$candidate"
    break
  fi
done

if [ -z "$PYTHON_BIN" ]; then
  echo "Error: python3 (3.9+) is required." >&2
  exit 2
fi

SCRIPT_DIR=""
if [ -n "${BASH_SOURCE[0]:-}" ] && [ -f "${BASH_SOURCE[0]}" ]; then
  SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
fi

if [ -n "$SCRIPT_DIR" ] && [ -f "$SCRIPT_DIR/install.py" ] && [ -f "$SCRIPT_DIR/../catalog.json" ]; then
  exec "$PYTHON_BIN" "$SCRIPT_DIR/install.py" "$@"
fi

TMP_DIR="$(mktemp -d "${TMPDIR:-/tmp}/agentskills-hub-XXXXXX")"
cleanup() { rm -rf "$TMP_DIR"; }
trap cleanup EXIT

git clone --depth 1 --quiet https://github.com/liujunnbb-star/AgentSkills.git "$TMP_DIR/AgentSkills"
"$PYTHON_BIN" "$TMP_DIR/AgentSkills/scripts/install.py" "$@"
