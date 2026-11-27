---
name: theory/g2_divergence/L4201_capped_early_arrival_obstruction/evidence
desc: Rerunnable complete-orbit certificate for the depth-two early-arrival obstruction.
tags: []
sources: []
created: 2026-10-26T05:40:00Z
updated: 2026-10-26T05:40:20Z
---

# theory/g2_divergence/L4201_capped_early_arrival_obstruction/evidence

[[theory/g2_divergence/L4201_capped_early_arrival_obstruction/_index|..]]

[[theory/g2_divergence/L4201_capped_early_arrival_obstruction/evidence/main.py|main.py]]: ...

***

`main.py` calls `check_capped_example` in the shared helper at
`wiki/research/spine_potential/g2_prime_top_density_kill_l528/inverse_unit_descent/evidence/util/inverse.py`.
It recomputes the orbit of 23547, all smaller positive orbits, and the exact
suffix score maxima through the first 1. No cached union or success output
is an input. An unfinished orbit raises after 10000 distinct values; every
orbit in this certificate completes within that resource guard.

The five grouped checks cover every clause of
[[theory/g2_divergence/L4201_capped_early_arrival_obstruction/_index|L4201]].
They are author checks, not an independent verification record.
