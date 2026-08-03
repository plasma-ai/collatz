#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
NODE_DIR="$(cd -- "$SCRIPT_DIR/../.." && pwd)"
PY="$NODE_DIR/tmp/venv/bin/python"

if [[ ! -x "$PY" ]]; then
  python3 -m venv "$NODE_DIR/tmp/venv"
fi

"$PY" "$SCRIPT_DIR/controls.py"
