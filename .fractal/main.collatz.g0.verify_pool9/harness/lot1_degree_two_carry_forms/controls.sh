#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
NODE_DIR="$(cd "$SCRIPT_DIR/../.." && pwd)"
PYTHON="${PYTHON:-python3}"
OUT="$NODE_DIR/tmp/lot1-controls"
mkdir -p "$OUT"

for control in d_unit_coefficient d_unfiltered_projection boundary_off_by_one; do
  log="$OUT/$control.txt"
  "$PYTHON" "$SCRIPT_DIR/audit.py" "$OUT/$control" --control "$control" \
    | tee "$log"
  grep -qx 'status=control-detected' "$log"
done

printf 'controls=3 detected=3\n'
printf 'status=pass\n'
