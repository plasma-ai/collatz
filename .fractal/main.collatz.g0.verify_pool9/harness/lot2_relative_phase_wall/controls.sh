#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
NODE_DIR="$(cd "$SCRIPT_DIR/../.." && pwd)"
PYTHON="${PYTHON:-python3}"
OUT="$NODE_DIR/tmp/lot2-controls"
mkdir -p "$OUT"

for control in \
  dual_generator_perturbed \
  hitset_sign_reversed \
  window_exponent_inflated \
  parseval_normalization_dropped \
  exemplar_wrong_factor
do
  log="$OUT/$control.txt"
  "$PYTHON" "$SCRIPT_DIR/audit.py" "$OUT/$control" --control "$control" \
    | tee "$log"
  grep -qx 'status=control-detected' "$log"
done

printf 'controls=5 detected=5\n'
printf 'status=pass\n'
