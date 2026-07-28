#!/bin/bash
# Runs every attack/verification leg for the L204 whole-row verification.
# Exit 0 iff all legs pass. Rerun from any state:
#   bash attacks/run_all.sh
# Legs A-D are pure-stdlib Python (int + fractions.Fraction, no floats,
# no third-party imports). Leg E extracts committed bytes at the pinned
# commit and reruns the author's evidence verbatim.
set -uo pipefail
cd "$(dirname "$(realpath "$0")")"
fail=0

for leg in leg_a_ledger_enum.py leg_b_jumpx_modular.py \
           leg_c_robustness_frontier.py leg_d_anchors_densities.py; do
  echo "=== $leg ==="
  python3 "$leg" || fail=1
  echo
done

echo "=== leg_e_verbatim_rerun.sh ==="
bash leg_e_verbatim_rerun.sh || fail=1

if [[ $fail -ne 0 ]]; then
  echo "run_all: FAILURES PRESENT"
else
  echo "run_all: all legs pass"
fi
exit $fail
