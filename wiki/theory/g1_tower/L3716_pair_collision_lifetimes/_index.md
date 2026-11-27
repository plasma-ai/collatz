---
name: theory/g1_tower/L3716_pair_collision_lifetimes
desc: Equal positive-state differences survive exactly their common dyadic valuation, while new collisions and the time norm prevent a closed diagonal source estimate.
tags: []
sources: []
id: L3716
statement: |
  Let T(x)=x/2 for even positive x and (a*x+c)/2 for odd positive x,
  where a>=3 is odd and c is +1 or -1. Suppose positive pairs (y,x)
  and (v,z) satisfy y-x=v-z=d!=0 and x!=z. Under simultaneous forward
  iteration their differences remain equal at shifts 0,...,r and
  disagree at shift r+1, where r=min(v2(d),v2(z-x)). Equivalently an
  existing equality survives one step exactly when all four states
  have the same parity. If the pairs are two instances of lag p in
  a distinct prefix of one orbit, r<p. A linear transfer depending
  only on lag and difference cannot represent the paired dynamics:
  source 27 has lag-two pairs (47,62),(46,61), both of difference -15,
  whose next differences are 40 and -69.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T11:03:35Z
updated: 2026-10-27T11:03:35Z
---

# theory/g1_tower/L3716_pair_collision_lifetimes

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3716_pair_collision_lifetimes/_proof|_proof]]: Parity classification proves the exact lifetime and exhibits an actual-source failure of diagonal transfer closure.

[[theory/g1_tower/L3716_pair_collision_lifetimes/evidence/_index|evidence/]]: Exact positive-pair parity comparisons, actual collision lifetimes and full source-flux norms with signed and quinary controls.

[[theory/g1_tower/L3716_pair_collision_lifetimes/source_flux|source_flux]]: The toll recovers absolute states from lag-one increments, while restoring time weights exposes the full cost of source telescoping.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) keeps the
multiplier, toll sign, positivity and the complete pair information.
The [source identity](source_flux.md) explains both the ordinary-state
information retained by increments and the time norm lost by an untimed
telescoping argument. [Evidence](evidence/_index.md) replays the witnesses
and the full finite domains with exact integer arithmetic.

**How to verify.** Read the proof and source identity, then run the command
in the evidence page. No independent verification or whole-pillar claim
is recorded.

## Roadmap

The collision statement is proved. It organizes existing coincidences into
chains but does not control their births. That distinction is required when
using the [[theory/g1_tower/L3715_lag_correlation_mass_bounds/_index|lag-count energy budget]]
to analyze the
[[theory/g1_tower/L3714_positive_real_graph_corrections/_index|positive-real coefficient certificate]].
The [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/_index|H1 estimate]]
still requires all newly born chains and higher signed convolutions.
