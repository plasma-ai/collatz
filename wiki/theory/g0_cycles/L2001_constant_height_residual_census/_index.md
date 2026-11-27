---
name: theory/g0_cycles/L2001_constant_height_residual_census
desc: "Complete bounded-arithmetic twisted graphs exclude heights 21 through 30, 32, 33, 34, and 36 for every period."
tags: []
sources: []
id: L2001
statement: |
  Let w be a positive integer exponent word of length 2t and total 2a,
  with D=2^a-3^t>0, M=2^a+3^t and constant absolute half-height H.
  For 21<=H<=30 and H in {32,33,34,36}, M does not divide rho(w).
  There is no period cutoff and no sum-conductor gcd hypothesis.
status: proved
tier: 0
depends_on: [L1082]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T07:51:32Z
---

# theory/g0_cycles/L2001_constant_height_residual_census

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2001_constant_height_residual_census/_proof|_proof]]: Complete seed and reversal graphs exclude a return through a reversal at each stated height.

***

**Dependency role.**
[[theory/g0_cycles/L1082_constant_magnitude_twisted_graph_exclusion/_index|L1082's proof supplies the twisted-graph reduction valid at arbitrary fixed height]].
Only its graph construction and seed argument are consumed here, not an
unstated extension of its finite computation. The new computation is in
the [proof](_proof.md).

**Standing.** Author-recorded, tier 0. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/evidence/_index|manual census evidence]]
replays all stated heights with explicit bounds before every 128-bit
transition; exceeding any arithmetic or traversal bound fails the run.
The height-31 calculation belongs to
[[theory/g0_cycles/L2002_height_31_walk_classification/_index|L2002's distinct closed-walk classification]].
The exploratory fixed-width sources are not premises.

## Roadmap

The stated finite-height residual exclusion is complete at author standing.
Together with L2002's coprimality result at height 31 and
[[theory/g0_cycles/L2007_reduced_twisted_graph_height_exclusion/_index|L2007's height-35 exclusion]],
it leaves the scoped residual target at heights at least 37, with 39 and
43 also excluded. This is a finite-height reduction, not a uniform one;
the remaining link is retained in the
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/_index|full-source sketch]].
