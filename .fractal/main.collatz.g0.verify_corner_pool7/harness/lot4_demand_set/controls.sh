#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
NODE_DIR="$(cd -- "$SCRIPT_DIR/../.." && pwd)"
ROOT="${1:-$NODE_DIR/tmp/frozen}"
PY="${PYTHON:-python3}"
SCRATCH="${2:-$(mktemp -d "$NODE_DIR/tmp/lot4_controls.XXXXXX")}"
PYTHONPATH="$SCRIPT_DIR" timeout 1200 "$PY" "$SCRIPT_DIR/controls.py" \
  --root "$ROOT" --scratch "$SCRATCH"
