#!/usr/bin/env bash
set -euo pipefail

PYTHON="${PYTHON:-python3}"
HERE="$(cd "$(dirname "$0")" && pwd)"
tmp_dir="$(mktemp -d "${TMPDIR:-/tmp}/r3-constant2.XXXXXX")"
trap 'rm -rf "$tmp_dir"' EXIT

common=(
  --max-word-length 12
  --forced-run-cap 64
  --max-sustain-depth 6
  --max-M 8
  --max-denominator-exponent 9
)

"$PYTHON" "$HERE/verify.py" "${common[@]}"

for mutation in renewal-plus offset-m-plus-two group-exponent-minus-one; do
  if "$PYTHON" "$HERE/verify.py" \
      "${common[@]}" --mutation "$mutation" \
      >"$tmp_dir/$mutation.log" 2>&1; then
    echo "ERROR: mutation $mutation unexpectedly passed"
    cat "$tmp_dir/$mutation.log"
    exit 1
  fi
  echo "EXPECTED RED: $mutation"
  tail -n 2 "$tmp_dir/$mutation.log"
done

echo "R3 AGGREGATE PASS: pinned twin refutation reproduced; 3/3 mutations red"
