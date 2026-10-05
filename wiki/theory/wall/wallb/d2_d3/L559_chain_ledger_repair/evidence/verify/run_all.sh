#!/usr/bin/env bash
# Adopted L559 keeper harness from verify_l558_l559 at the pin frozen for the review of 2026-07-27.
# The dump is a labeled author-route data source; B/C are verifier legs.
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO="$(git -C "$HERE" rev-parse --show-toplevel)"
PY="${PYTHON:-python3}"
export PYTHONPATH="$REPO${PYTHONPATH:+:$PYTHONPATH}"
rm -rf "$HERE/data"
fail=0
"$PY" "$HERE/l559_dump_chains.py" || fail=1
"$PY" "$HERE/l559_leg_b_forward.py" || fail=1
"$PY" "$HERE/l559_leg_c_algebra.py" || fail=1
if [[ $fail -eq 0 ]]; then
  echo "L559 verify keeper: ALL LEGS PASS"
else
  echo "L559 verify keeper: FAILURES PRESENT"
fi
rm -rf "$HERE/data"
exit $fail
