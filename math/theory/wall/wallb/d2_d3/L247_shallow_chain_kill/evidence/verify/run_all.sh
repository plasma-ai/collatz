#!/bin/bash
# L247 verification harness — runs every leg; exits 0 iff all pass.
# Written by the independent verifier against the revision frozen for
# the review of 2026-07-27 (see _index.md).
# See README.txt for the legs, the disjointness statement, and the
# exact-arithmetic discipline. Rerun: bash run_all.sh
set -uo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
PY=${PLASMA_PY:-python3}
fail=0

echo "== leg A: author-route rerun from committed bytes at the pin =="
bash "$HERE/leg_a_author_rerun.sh" || fail=1

echo
echo "== leg B: structurally disjoint forward/affine reproduction =="
"$PY" "$HERE/leg_b_forward_affine.py" || fail=1

echo
echo "== leg C: adversarial lemma attacks =="
"$PY" "$HERE/leg_c_lemma_attacks.py" || fail=1

echo
echo "== Gate B legs: whole-row re-verification (subject frozen_subject_2, reviewed 2026-07-27) =="
for leg in l247_backward_algebra l247_fixtures l247_tc_fence l247_gamma_sign \
           l247_disjoint_forward; do
    "$PY" "$HERE/$leg.py" || fail=1
done

echo
if [[ $fail -eq 0 ]]; then echo "run_all: ALL LEGS PASS"
else echo "run_all: FAILURES PRESENT"; fi
exit $fail
