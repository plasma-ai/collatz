---
name: theory/models_computation/non_well_founded_loop_exclusion/L5350_affine_arctic_dimension_obstruction/evidence
desc: "Exact positive-integer paths, suffix comparisons and a solver-free exhaustive check of the 35-vertex distinct-state graph."
tags: []
sources: []
created: 2026-10-26T16:42:22Z
updated: 2026-12-03T23:31:41Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5350_affine_arctic_dimension_obstruction/evidence

[[theory/models_computation/non_well_founded_loop_exclusion/L5350_affine_arctic_dimension_obstruction/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5350_affine_arctic_dimension_obstruction/evidence/main.py|main.py]]: ...

***

`main.py` checks the finite certificate of distinct states kept in
`assets/distinct_states.json`, with the module `util/distinct_states.py`.
It verifies every retained path and graph edge, exhausts the
three-colouring problem and checks a four-colouring, in integer
arithmetic and in under a second, with no outside solver and no sampling.
From the repository root run `uv run --no-sync python` with the path of
this folder's `main.py`. The reduction for every size is proved on the
owning claim and is not established by this finite program.
