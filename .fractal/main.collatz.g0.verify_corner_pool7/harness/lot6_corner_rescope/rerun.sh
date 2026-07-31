#!/usr/bin/env bash
set -euo pipefail

HERE="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
NODE="$(cd -- "$HERE/../.." && pwd)"
if (($# < 2)); then
  printf 'usage: %s FROZEN_ROOT LIVE_LEMMAS [FRESH_OUTPUT_DIR]\n' "$0" >&2
  exit 2
fi
ROOT="$1"
LEDGER="$2"
OUT="${3:-/tmp/lot6_corner_rescope}"
PY="${PYTHON:-python3}"

test -f "$ROOT/.frozen-pin"
test "$(cat "$ROOT/.frozen-pin")" = \
  "95fc8d11302a29f2171f09b9a0c0d9e8fedb5c4d"
test -f "$LEDGER"
test ! -e "$OUT"
mkdir -p "$OUT"

timeout 900 env PYTHONDONTWRITEBYTECODE=1 "$PY" -B -u "$HERE/audit.py" \
  --root "$ROOT" --ledger "$LEDGER" --scratch "$OUT/audit"
timeout 1200 env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$HERE" \
  "$PY" -B -u "$HERE/controls.py" \
  --root "$ROOT" --ledger "$LEDGER" --scratch "$OUT/controls"
