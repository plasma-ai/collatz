#!/usr/bin/env bash
# Adopted L248 keeper harness from the batch verification at the pin frozen for the review of 2026-07-27.
# Three verifier-written legs; exit 0 iff every leg passes.
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY="${PYTHON:-python3}"
fail=0
"$PY" "$HERE/l248_slope_cone.py" || fail=1
"$PY" "$HERE/l248_pow2_scoping.py" || fail=1
"$PY" "$HERE/l248_corridor_text.py" || fail=1
if [[ $fail -eq 0 ]]; then
  echo "L248 verify keeper: ALL LEGS PASS"
else
  echo "L248 verify keeper: FAILURES PRESENT"
fi
exit $fail
