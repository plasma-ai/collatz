#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
NODE_DIR="$(cd "$SCRIPT_DIR/../.." && pwd)"
PYTHON="${PYTHON:-python3}"
OUT="${1:-$NODE_DIR/tmp/lot5-controls}"
FROZEN="${2:?frozen root required}"
AUTHOR_CLEAN="${3:?author clean output required}"
AUTHOR_CLEAN_EXIT="${4:?author clean exit required}"
AUTHOR_CONTROL_ERR="${5:?author control stderr required}"
AUTHOR_CONTROL_EXIT="${6:?author control exit required}"
COLD_WALK_ERR="${7:?cold walk stderr required}"
COLD_WALK_EXIT="${8:?cold walk exit required}"
BASELINE_CACHE="${9:?baseline audit JSON required}"

mkdir -p "$OUT"

for control in \
  fidelity_wrong_witness \
  corner_analogue \
  checker_gate_suppressed \
  walk_path_rebased \
  profile_total_shift \
  scope_broadened
do
  log="$OUT/$control.txt"
  nice -n 15 "$PYTHON" "$SCRIPT_DIR/audit.py" "$OUT/$control" \
    --frozen-root "$FROZEN" \
    --author-clean-output "$AUTHOR_CLEAN" \
    --author-clean-exit "$AUTHOR_CLEAN_EXIT" \
    --author-control-stderr "$AUTHOR_CONTROL_ERR" \
    --author-control-exit "$AUTHOR_CONTROL_EXIT" \
    --cold-walk-stderr "$COLD_WALK_ERR" \
    --cold-walk-exit "$COLD_WALK_EXIT" \
    --baseline-cache "$BASELINE_CACHE" \
    --control "$control" | tee "$log"
  grep -qx "control=$control" "$log"
  grep -qx 'status=control-detected' "$log"
done

printf 'verifier_controls=6 detected=6\n'
printf 'status=pass\n'
