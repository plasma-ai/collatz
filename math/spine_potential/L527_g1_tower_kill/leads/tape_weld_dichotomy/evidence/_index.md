---
name: spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence
desc: |
  Five independent checkers: the dichotomy's surviving lemmas and
  exact densities (the seed-1 kill, the 249,944-prefix exact count),
  the band-run kill at all seven computable bands with the corrected
  sheet attribution, the lane-closure relation with the exhaustive
  A=19 injectivity sweep, the repaired omitted-rule and finite-prefix
  identities, and the lift-freedom/zero-run-sign/band-vacuity leg
  (escaping census, per-orbit sign law, -1-in-<2> rung table,
  pre-period margins), with a seven-mutation scratch-copy audit.
tags: []
sources: []
created: 2026-07-30T13:27:09Z
updated: 2026-07-31T15:08:54Z
---

# spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence

[[spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence/band_run_route.py|band_run_route.py]]: The band-run kill: the principal-orbit run bound (governing the
minus-sheet words) exceeds every ladder band length (7 bands), the
forcing thresholds, coset prefix counts at two rungs with the
corrected sheet binding, and the exact two-sheet minima `1/11` at
`(19,12)` — 6 checks. The count, threshold, and minima predicates are
exit-determining; report-only prose is not described as gated.

[[spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence/lane_closure.py|lane_closure.py]]: Lane closure: convergent sign alternation, the coherence twist at
4,980 consecutive-rung cells, twist unwinding equal to prefix
compatibility, and the exhaustive A=19 injectivity sweep — 4
exit-determining checks.

[[spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence/lift_freedom_and_band_sign.py|lift_freedom_and_band_sign.py]]: THEOREM (lift freedom), Lemma 2 (zero-run sign) and THEOREM (band
vacuity): every prefix predicate realized by an explicit rule at
(8,5) plus random (S,F) pairs, the height-H reachable-residue count
at both conductors, the per-orbit cycle zero-run law with the
sign-split accounting at D=13 and D=7153, the exhaustive
escaping-census classification at (19,12) (none of the 256
all-zero-band prefixes has Xhat in <2>), the -1-in-<2> rung table
by factorization, the pre-period margins, and the integer-slice
vacuity censuses — 18 checks. The `0/182/74` split and exact
positive rational densities are exit-determining; decimal densities are
report strings only and may underflow. A built-in `--inject-fault` twin
guards the live content.

[[spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence/main.py|main.py]]: Exit-determining driver: runs the five checkers, requires RESULT
PASS, zero failures, the 8/6/4/5/18 check floors, and every
required named check.

[[spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence/mutation_audit.py|mutation_audit.py]]: Scratch-copy mutation audit (ruling iv): a seed-1 unit claim, an
inflated principal minimum, a flipped coherence sign, an inverted
omitted-rule target, a deleted tail term, a governing-orbit sign
swap, and a broken freedom inverse must each exit nonzero at the
named check.

[[spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence/repair_checks.py|repair_checks.py]]: Exact repair checks: an explicit fixed omitted lift rule realizes
the prescribed bit on every one of 256 words, the corrected
finite-prefix identity holds on an exact-rational grid, and an
explicit parity word refutes the discarded sequence dichotomy.

[[spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence/verify/_index|verify/]]: Preserved disjoint verifier legs and candidate records for two pinned
surfaces: refuted-as-stated on the original frozen package, and
refutation-failed on the repaired package at pin 078a0492 (Wave 5).

[[spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence/weld_dichotomy.py|weld_dichotomy.py]]: Clauses (a)-(d) and (g): the seed-1 universal kill at all eight
rungs, unit lifts with identical prefixes, the coset index and
sheet split at (19,12), the exact 249,944-of-524,288 prefix count
against an independently fixed expected constant, the exhaustive rung-3 count, and
the finite-prefix-change illustration — 8 exit-determining checks.

***

`main.py` (`python3 main.py`, a few minutes, stdlib only) runs the five
checkers beside it and exits 0 exactly when all 41 named checks pass with
`RESULT PASS`, zero failures, and every required substring present.
`mutation_audit.py` (`python3 mutation_audit.py`) patches scratch copies
only — the committed checkers are never modified — and exits 0 exactly
when all seven planted mutations die at their intended named checks.
Output directories default beside the drivers; both accept an explicit
output path as their first argument.
