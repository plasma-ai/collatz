---
name: spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence
desc: |
  Three independent checkers: the dichotomy's lemmas and exact
  densities (freeness, prefix invisibility, equidistribution, the
  universal seed-1 kill, the 249,944-prefix exact count), the
  band-run kill at all seven computable ladder bands, and the
  coherence/lane-closure relation with the exhaustive A=19
  injectivity sweep, with a three-mutation scratch-copy audit.
tags: []
sources: []
created: 2026-07-30T13:27:09Z
updated: 2026-07-30T13:27:09Z
---

# spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence

[[spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence/band_run_route.py|band_run_route.py]]: The band-run kill: the principal coset's full-period run bound
exceeds every ladder band length (7 bands), the forcing thresholds,
exhaustive principal-coset prefix counts at two rungs, and the
two-sheet minima at (19,12) — 6 exit-determining checks.

[[spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence/lane_closure.py|lane_closure.py]]: Lane closure: convergent sign alternation, the coherence twist at
4,980 consecutive-rung cells, twist unwinding equal to prefix
compatibility, and the exhaustive A=19 injectivity sweep — 4
exit-determining checks.

[[spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence/main.py|main.py]]: Exit-determining driver: runs the three checkers, requires RESULT
PASS, zero failures, the 8/6/4 check floors, and every required
named check.

[[spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence/mutation_audit.py|mutation_audit.py]]: Scratch-copy mutation audit (ruling iv): a seed-1 unit claim, an
inflated principal minimum, and a flipped coherence sign must each
exit nonzero at the named check.

[[spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence/mutation_output/_index|mutation_output/]]: ...

[[spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence/weld_dichotomy.py|weld_dichotomy.py]]: Clauses (a)-(d) and (g): the seed-1 universal kill at all eight
rungs, unit lifts with identical prefixes, the coset index and
sheet split at (19,12), the exact 249,944-of-524,288 prefix count
against the uniform prediction, the exhaustive rung-3 count, and
the finite-prefix-change illustration — 8 exit-determining checks.

***

`main.py` (`python3 main.py`, a few minutes, stdlib only) runs the three
checkers beside it and exits 0 exactly when all 18 named checks pass with
`RESULT PASS`, zero failures, and every required substring present.
`mutation_audit.py` (`python3 mutation_audit.py`) patches scratch copies
only — the committed checkers are never modified — and exits 0 exactly
when all three planted mutations die at their intended named checks.
Output directories default beside the drivers; both accept an explicit
output path as their first argument.
