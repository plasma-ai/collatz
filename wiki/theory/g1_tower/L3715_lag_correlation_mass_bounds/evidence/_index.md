---
name: theory/g1_tower/L3715_lag_correlation_mass_bounds/evidence
desc: Independent exact pair-sum and lag-count expansions, complete odd-run returns and the relaxed sequence's finite witnesses.
tags: []
sources: []
created: 2026-10-27T11:03:35Z
updated: 2026-10-27T11:03:35Z
---

# theory/g1_tower/L3715_lag_correlation_mass_bounds/evidence

[[theory/g1_tower/L3715_lag_correlation_mass_bounds/_index|..]]

[[theory/g1_tower/L3715_lag_correlation_mass_bounds/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3715_lag_correlation_mass_bounds/evidence/main.py
```

The driver uses exact Python integers, takes a few seconds, and writes
nothing. Both default and `--quick` run the full declared finite domain.
It independently expands the fourth moment by pair sums, checks all
distinct complete returns from odd sources 3 through 159 for (3,+1),
(3,-1), and (5,+1), and checks parity-run bounds on ternary transients
from 1 through 159. The asset names the deep-run and relaxed-sequence
witnesses. Their counts are recomputed, not read as success records.

The infinite lower bounds and the counterexample's unbounded mass are
mathematical arguments in the proof. These finite checks provide no H1
upper estimate, asymptotic experiment, or independent verification.
