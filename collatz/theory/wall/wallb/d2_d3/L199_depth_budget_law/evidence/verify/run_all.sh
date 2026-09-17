#!/bin/bash
# Verify harness for L199, written by the independent verification node.
# Runs every attack/reproduction leg; exits 0 iff all pass.
#
# Discipline: exact integer arithmetic on every claim-bearing path (no
# floats anywhere in the legs); every leg is deterministic and bounded
# by constants visible in its source; each leg's docstring names the
# input that would make it fail. Legs A-F are the verifier's own code,
# independent of the author's evidence; leg E is the flagship
# structurally disjoint reproduction (word-side enumeration vs the
# author's start-side orbits); leg H reruns the author's committed
# evidence verbatim from the pinned bytes (reproducibility notes are
# claims).
#
# Rerun from a clean clone of this repo:
#   bash collatz/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/run_all.sh
set -uo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
fail=0

for leg in leg_a_bijection_inverse leg_b_budget_floor leg_c_anchor \
           leg_d_horizon_forcing leg_e_census_words leg_f_schedule; do
  echo "== $leg"
  python3 "$HERE/$leg.py" || fail=1
done

echo "== leg_h_author_rerun"
bash "$HERE/leg_h_author_rerun.sh" || fail=1

echo "RUN_ALL: $([[ $fail -eq 0 ]] && echo ALL LEGS PASS || echo FAILURES PRESENT)"
exit $fail
