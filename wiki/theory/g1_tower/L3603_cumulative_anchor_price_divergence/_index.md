---
name: theory/g1_tower/L3603_cumulative_anchor_price_divergence
desc: Fixed-run concentration and present-dominated mass force the sum of original-prefix odd counts to dominate elapsed time on any hypothetical H1 integer orbit.
tags: []
sources: []
id: L3603
statement: |
  Assume the fixed-term concentration estimate of L1452. On one fixed
  positive-integer shortcut 3x+1 orbit satisfying H1, let c_i be
  consecutive sufficiently late present-dominated anchors, let d_i be
  their depths, and put e_i=c_i+d_i, N_j=e_j-e_0 and
  F_j=sum_(i=1..j)d_i. Let a_i count all odd letters in [e_0,c_i).
  Then (sum_(i=1..j)a_i)/N_j tends to positive infinity. In particular,
  for every fixed kappa>0 and every sequence L_j>=0,
  (F_j-kappa*sum_(i=1..j)a_i-L_j)/N_j tends to negative infinity.
  This excludes a positive linear lower bound obtained by subtracting
  these cumulative per-anchor prices from F_j and additional nonnegative
  losses. It does not assert existence of an H1 orbit or exclude a
  different resource with a proved paid block law. [map: shortcut T]
status: proved
tier: 0
depends_on: [L1452, L1453]
created: 2026-10-26T22:35:29Z
updated: 2026-10-26T22:35:29Z
---

# theory/g1_tower/L3603_cumulative_anchor_price_divergence

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3603_cumulative_anchor_price_divergence/_proof|_proof]]: A fixed positive fraction of elapsed time remains outside every fixed tail of pd runs, and each earlier run is charged at least once per remaining anchor.

***

**Standing.** Author-recorded, tier 0, conditional on the published
fixed-dimensional source premise consumed by L1452. This is a necessary
property of a hypothetical H1 integer orbit and an obstruction to one
proposed lower bound, not a proof of L527.

**Dependency roles.**
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452 bounds
the mass of any fixed number of selected runs from the same original
anchor]], and
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 supplies
the strict two-fifths mass bound at the pd exits]]. The constants are
never made uniform in the selected run count.

**How to verify.** Read the short [proof](_proof.md), including the order
of limits and the fixed-original-bank hypothesis. Its statements are
analytic consequences of the two cited bounds; a finite H1-like word
cannot verify them for an infinite positive-integer orbit.

## Roadmap

The stated conclusion is proved at author standing. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/record_transport|record
transport sketch]] must replace this repeated prefix charge if it is to
supply the missing paid H1 estimate. No such replacement is asserted.
