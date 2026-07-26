---
name: models_computation/L497_m3_survival_growth_floor/doors/beat_the_worst_window
desc: |
  Dormant door: push the certified lower rate above 19/10. The
  floor pays twice for uniformity -- it charges every position the
  WORST window and starts every window at the worst admissible
  excess -- so the two named routes are frequency-weighting the
  blocks (Sturmian visit frequencies) and carrying the boundary
  excess distribution through the chain; the honesty constraints
  each must satisfy are recorded here.
tags: []
sources: []
status: dormant
created: 2026-07-23T17:05:00Z
updated: 2026-07-23T17:05:00Z
---

# models_computation/L497_m3_survival_growth_floor/doors/beat_the_worst_window

[[models_computation/L497_m3_survival_growth_floor/doors/_index|..]]

***

**Dormant.** The certified floor 19/10 sits visibly below
the certificate's own data -- B(3, 512)^(1/512) is near 2^(477/512)
(display ~1.907) and the upper wall of the pair is r3 ~ 1.932 -- so
there is real room, and two identified relaxations to consume.

**Route 1: longer windows.** The same mechanism at larger L cannot
decrease B^(1/L) below any occurring rate and empirically climbs
toward it. Cost grows roughly like L^3 in the DP (more blocks, each
longer, with wider vectors); the certificate stays a single integer
inequality. This is the mechanical route: nothing new to prove,
strictly better constants, diminishing returns.

**Route 2: frequency-weight the blocks.** The floor charges every
position the worst block, but the blocks occur with Sturmian visit
frequencies (each cell of the partition is visited with frequency
its length, by unique ergodicity of the rotation). A product of
per-block floors weighted by certified rational lower bounds on the
visit frequencies would beat the uniform minimum. The honesty
constraint: frequencies must enter through exact certified bounds
on cell lengths (integer power comparisons again, via three-distance
structure), not through ergodic limits invoked without rate -- a
frequency claim without a certified error term reintroduces exactly
the uniformity gap the worst-window floor was built to avoid.

**Route 3: carry the boundary excess distribution.** Chaining drops
to colsum_0 at every window boundary (shift monotonicity's worst
case), but the actual excess vector at a boundary is spread upward,
where column sums are strictly larger. Any improvement must certify
a lower bound on the mass above a threshold excess uniformly over
positions -- a statement about the cocycle's excess profile that
nothing in this cluster provides.

**Ceiling.** The pair's upper wall r3 (see
[[models_computation/L498_m3_survival_upper_bound/_index|L498]])
bounds what any route can reach; a certified floor exceeding r3
would refute L498, so progress reports against this door should
state their target rate against the window [19/10, r3] explicitly.
