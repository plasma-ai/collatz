#!/bin/sh
# Rerun every leg of the L199 refutation review from the repository root:
#   sh wiki/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/refutation_review/run_all.sh
# Each leg exits nonzero on any failed check; outputs go to stdout.
set -e
here=wiki/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/refutation_review
for leg in leg_a_lemma_boundary leg_b_census leg_c_deep_enders leg_d_fixed_vector; do
  echo "== $leg"
  uv run --no-sync python "$here/$leg.py"
done
