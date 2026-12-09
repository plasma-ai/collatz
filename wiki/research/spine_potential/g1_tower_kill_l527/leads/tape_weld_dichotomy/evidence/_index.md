---
name: research/spine_potential/g1_tower_kill_l527/leads/tape_weld_dichotomy/evidence
desc: |
  Five independent checkers: the dichotomy's surviving lemmas and exact
  densities (the seed-1 kill, the 249,944-prefix exact count), the
  band-run kill at all seven computable bands with the corrected sheet
  attribution, the lane-closure relation with the exhaustive A=19
  injectivity sweep, the repaired omitted-rule and finite-prefix
  identities, and the lift-freedom/zero-run-sign/band-vacuity leg, with
  a seven-mutation scratch-copy audit.
tags: []
sources: []
created: 2026-07-30T13:27:09Z
updated: 2026-12-09T06:13:26Z
---

# research/spine_potential/g1_tower_kill_l527/leads/tape_weld_dichotomy/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/tape_weld_dichotomy/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/tape_weld_dichotomy/evidence/band_run_route.py|band_run_route.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/tape_weld_dichotomy/evidence/lane_closure.py|lane_closure.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/tape_weld_dichotomy/evidence/lift_freedom_and_band_sign.py|lift_freedom_and_band_sign.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/tape_weld_dichotomy/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/tape_weld_dichotomy/evidence/mutation_audit.py|mutation_audit.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/tape_weld_dichotomy/evidence/repair_checks.py|repair_checks.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/tape_weld_dichotomy/evidence/verify/_index|verify/]]: Preserved disjoint verifier legs and candidate records for two pinned
surfaces: refuted-as-stated on the package frozen on 2026-07-31 (the
lead's second verification), and refutation-failed on the repaired
package as of 2026-07-31.

[[research/spine_potential/g1_tower_kill_l527/leads/tape_weld_dichotomy/evidence/weld_dichotomy.py|weld_dichotomy.py]]: ...

***

`main.py` (`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/leads/tape_weld_dichotomy/evidence/main.py`, a few minutes, stdlib only) runs the five
checkers beside it and exits 0 exactly when all 41 named checks pass with
`RESULT PASS`, zero failures, and every required substring present.
`mutation_audit.py` (`python3 mutation_audit.py`) patches scratch copies
only — the committed checkers are never modified — and exits 0 exactly
when all seven planted mutations die at their intended named checks.
Output directories default beside the drivers; both accept an explicit
output path as their first argument.
