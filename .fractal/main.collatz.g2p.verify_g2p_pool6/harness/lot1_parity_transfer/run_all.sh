#!/usr/bin/env bash
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
NODE_ROOT="$(cd "$HERE/../.." && pwd)"
PYTHON="${PYTHON:-python3}"
ARGS=(
  --max-word-length 10
  --random-cases 4096
  --max-bits 256
  --seed 5407072
)

"$PYTHON" "$HERE/verify.py" "${ARGS[@]}" --mutation none

mkdir -p "$NODE_ROOT/tmp/lot1_parity_transfer_mutations"
for mutation in flip-first-parity drop-carrier-row; do
  log="$NODE_ROOT/tmp/lot1_parity_transfer_mutations/$mutation.log"
  set +e
  "$PYTHON" "$HERE/verify.py" "${ARGS[@]}" --mutation "$mutation" >"$log" 2>&1
  rc=$?
  set -e
  cat "$log"
  if [[ "$rc" -eq 0 ]]; then
    echo "MUTATION CHECK FAIL: $mutation was not rejected" >&2
    exit 1
  fi
  echo "MUTATION REJECTED AS EXPECTED: $mutation (exit $rc)"
done

echo "LOT 1 HARNESS AND MUTATION CHECKS PASS"
