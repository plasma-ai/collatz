---
name: research/spine_potential/g2_prime_top_density_kill_l528/inverse_unit_descent/evidence
desc: Exact positive replay, complete smaller-start forests and finite inverse-graph exhaustion.
tags: []
sources: []
created: 2026-10-26T05:40:00Z
updated: 2026-10-26T05:40:20Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/inverse_unit_descent/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/inverse_unit_descent/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/inverse_unit_descent/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/inverse_unit_descent/evidence/main.py
```

The driver recomputes the finite statements in the
[[research/spine_potential/g2_prime_top_density_kill_l528/inverse_unit_descent/policy_failures|policy failure tests]]
and [[research/spine_potential/g2_prime_top_density_kill_l528/inverse_unit_descent/controls|signed, quinary and height controls]].
It also runs the complete certificate of
[[theory/g2_divergence/L4201_capped_early_arrival_obstruction/_index|L4201]].
The grouped checks are author evidence only, not independent review or
a proof of L528. No random sampling or floating-point computation is used.

`util/inverse.py` follows every smaller start to its first repeated
value. Its 10000-value resource guard raises an error on an unfinished
orbit; it never turns a cutoff into absence. Forest membership therefore
covers every forward horizon. Capped membership stops at the first vertex
above the specified depth cap. True pd times use the complete future to
the 1,2 cycle and exact suffix maxima of `3d(y_k)-2k`.

`assets/paths.json` holds three positive integer witness paths, with their
original thresholds, endpoints and proposed minimum peaks. The checker
replays them and exhausts the full inverse graph below each proposed
peak, then finds a path at that peak. These paths are mathematical
inputs, not saved success output.

The complete forests use all starts below the stated n, up to the
largest retained n=183067. The guard rectangle is 1<=y<=500 and
1<=j<=6 for the three signed/quinary maps. The 5x+1 trace has exactly
20000 steps and makes no claim beyond them. Replenishment tests use
r=1,...,4 with the exact modularly defined exponents; no large decimal
output is required. All obligations use explicit checks and remain
active under `python -O`. No file is generated in the evidence tree.
