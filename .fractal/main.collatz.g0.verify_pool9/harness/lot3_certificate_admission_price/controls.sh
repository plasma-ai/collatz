#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
NODE_DIR="$(cd "$SCRIPT_DIR/../.." && pwd)"
PYTHON="${PYTHON:-python3}"
OUT="${1:-$NODE_DIR/tmp/lot3-controls}"
mkdir -p "$OUT"

for control in \
  gap_off_by_one \
  state_interval_include_r0 \
  drop_75_support_endpoint \
  mutate_95_hit_count \
  wrong_d6_factor
do
  log="$OUT/$control.txt"
  nice -n 15 "$PYTHON" "$SCRIPT_DIR/audit.py" "$OUT/$control" \
    --control "$control" | tee "$log"
  grep -qx "control=$control" "$log"
  grep -qx 'status=control-detected' "$log"
done

printf 'verifier_controls=5 detected=5\n'
printf 'status=pass\n'
