#!/usr/bin/env bash
set -euo pipefail

PYTHON="${PYTHON:-python3}"
HERE="$(cd "$(dirname "$0")" && pwd)"
tmp_dir="$(mktemp -d "${TMPDIR:-/tmp}/m2-margin.XXXXXX")"
trap 'rm -rf "$tmp_dir"' EXIT

common=(--max-n 14 --max-anchor-D 24 --max-margin 8)
"$PYTHON" "$HERE/verify.py" "${common[@]}"

for mutation in constant-minus-one drop-endpoint-shift; do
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

echo "M2 HARNESS PASS: unmutated claim green; 2/2 mutations red"
