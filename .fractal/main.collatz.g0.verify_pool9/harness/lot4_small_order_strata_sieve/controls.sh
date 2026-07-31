#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
NODE_DIR="$(cd "$SCRIPT_DIR/../.." && pwd)"
PYTHON="${PYTHON:-python3}"
OUT="${1:-$NODE_DIR/tmp/lot4-controls}"
SCAN_CACHE="${2:?scan cache path required}"
AUTHOR_CLEAN="${3:?author clean JSON path required}"
AUTHOR_ANCHOR="${4:?author anchor JSON path required}"
AUTHOR_MUTATED="${5:?author mutated JSON path required}"
AUTHOR_SOURCE="${6:?author source path required}"
AUTHOR_MUTATED_EXIT="${7:?author mutated exit status required}"

mkdir -p "$OUT"

for control in \
  radical_only \
  scan_wrong_exponent \
  range_truncated \
  order_single_base \
  anchor_wrong_prime \
  gate_fixed
do
  log="$OUT/$control.txt"
  nice -n 15 "$PYTHON" "$SCRIPT_DIR/audit.py" "$OUT/$control" \
    --scan-cache "$SCAN_CACHE" \
    --author-clean "$AUTHOR_CLEAN" \
    --author-anchor "$AUTHOR_ANCHOR" \
    --author-mutated "$AUTHOR_MUTATED" \
    --author-mutated-exit "$AUTHOR_MUTATED_EXIT" \
    --author-source "$AUTHOR_SOURCE" \
    --control "$control" | tee "$log"
  grep -qx "control=$control" "$log"
  grep -qx 'status=control-detected' "$log"
done

printf 'verifier_controls=6 detected=6\n'
printf 'status=pass\n'
