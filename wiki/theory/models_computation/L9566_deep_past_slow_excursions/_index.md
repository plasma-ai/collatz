---
name: theory/models_computation/L9566_deep_past_slow_excursions
desc: "Long down-up first-record excursions can have arbitrarily deep actual incoming paths at the same integer root."
tags: []
sources: []
id: L9566
statement: |
  For every 0<eta<1 and every positive integer K there is a positive
  integer r=8 modulo 9 with D(r)>=K, whose first strict record exists and
  has elapsed shortcut time ell(r)>=eta log2 r. Here D(r) is the greatest
  length of a native path ending at r with all proper vertices below r.
  The incoming path and the complete outgoing excursion concatenate at the
  same r to one pairwise-distinct positive integer path.
  Thus bounded incoming depth cannot uniformly pay all slow excursions at
  any such threshold. No failure of a joint logarithmic clock bound is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T14:40:00Z
updated: 2026-10-28T14:54:46Z
---

# theory/models_computation/L9566_deep_past_slow_excursions

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9566_deep_past_slow_excursions/_proof|_proof]]: Long down-up first-record excursions can have arbitrarily deep actual incoming paths at the same integer root.

***

**Standing.** Author-recorded theorem, tier 0; no independent review or Lean verification.

Read the [complete argument](_proof.md).

The [[research/record_depth_duality/escaping_images/record_clocks/_index|record-clock sketch]] states the complete conditional boundedness argument and its gaps. Its [[research/record_depth_duality/escaping_images/record_clocks/evidence/_index|executable evidence]] reconstructs the finite witnesses; it does not prove a uniform bound.

## Roadmap

The stated result is proved at author standing. The research sketch identifies the uniform hypotheses it does not supply.
