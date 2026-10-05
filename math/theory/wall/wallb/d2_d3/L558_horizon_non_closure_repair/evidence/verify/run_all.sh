#!/usr/bin/env bash
# Adopted L558 keeper harness from verify_l558_l559 at the pin frozen for the review of 2026-07-27.
# Exact arithmetic; exits nonzero if any named verifier leg fails.
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO="$(git -C "$HERE" rev-parse --show-toplevel)"
PY="${PYTHON:-python3}"
export PYTHONPATH="$REPO${PYTHONPATH:+:$PYTHONPATH}"
fail=0
for leg in   l558_leg_a_families.py   l558_leg_b_fibers.py   l558_leg_c_cone.py; do
  "$PY" "$HERE/$leg" || fail=1
done
if [[ $fail -eq 0 ]]; then
  echo "L558 verify keeper: ALL LEGS PASS"
else
  echo "L558 verify keeper: FAILURES PRESENT"
fi
exit $fail
