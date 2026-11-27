---
name: theory/models_computation/non_well_founded_loop_exclusion/L5352_arctic_coefficient_bound/evidence
desc: "Exact integer trajectory and parity counts for the coefficient lower bound."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T17:58:03Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5352_arctic_coefficient_bound/evidence

[[theory/models_computation/non_well_founded_loop_exclusion/L5352_arctic_coefficient_bound/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5352_arctic_coefficient_bound/evidence/main.py|main.py]]: ...

***

[main.py](main.py) recomputes the trajectory with unbounded Python integer
arithmetic. No cached trajectory or solver result is used as a premise.
The maximum iteration count is an explicit guard, not a stopping-time
assumption; exceeding it fails the check.
