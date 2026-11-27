---
name: theory/models_computation/non_well_founded_loop_exclusion/L5365_coupled_permutation_obstruction/evidence
desc: "Exact symbolic duals for every cycle in the six-state permutation graph."
tags: []
sources: []
created: 2026-10-27T01:30:00Z
updated: 2026-10-27T01:46:44Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5365_coupled_permutation_obstruction/evidence

[[theory/models_computation/non_well_founded_loop_exclusion/L5365_coupled_permutation_obstruction/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5365_coupled_permutation_obstruction/evidence/main.py|main.py]]: ...

***

`main.py` reconstructs the 72 symbolic rows from periods 3,5,7 and
prefixes 1 through 4095, compares them to `assets/duals.json`, and
checks nonnegative rational multiplier identities for both signs of
every required cycle. It checks the directed cycle-space rank too.
The stored multipliers were found by exact linear real arithmetic;
the checker uses only standard-library integers and fractions and the
repository's Checker. It does not require a solver or trust stored
success flags. The 18 monomials are treated as independent coordinates,
so the identities hold for every initial positive vector and every
signed pair of coupling rows.

Run from the repository root with
`uv run --no-sync python wiki/theory/models_computation/non_well_founded_loop_exclusion/L5365_coupled_permutation_obstruction/evidence/main.py`.
Expected runtime is a few seconds. This verifies the finite algebraic
premise in the unit-scale proof, not the asymptotic integer arguments.
