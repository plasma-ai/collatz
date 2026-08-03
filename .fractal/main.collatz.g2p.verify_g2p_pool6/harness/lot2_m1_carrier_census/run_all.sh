#!/usr/bin/env bash
set -euo pipefail

PYTHON="${PYTHON:-python3}"
HERE="$(cd "$(dirname "$0")" && pwd)"
tmp_dir="$(mktemp -d "${TMPDIR:-/tmp}/m1-carrier.XXXXXX")"
trap 'rm -rf "$tmp_dir"' EXIT

"$PYTHON" "$HERE/verify.py" --max-word-length 10

for mutation in flip-cell phase-dependent; do
  if "$PYTHON" "$HERE/verify.py" \
      --max-word-length 10 --mutation "$mutation" \
      >"$tmp_dir/$mutation.log" 2>&1; then
    echo "ERROR: mutation $mutation unexpectedly passed"
    cat "$tmp_dir/$mutation.log"
    exit 1
  fi
  echo "EXPECTED RED: $mutation"
  tail -n 2 "$tmp_dir/$mutation.log"
done

echo "M1 HARNESS PASS: exact census green; consequence non-entailment exhibited; 2/2 census mutations red"
