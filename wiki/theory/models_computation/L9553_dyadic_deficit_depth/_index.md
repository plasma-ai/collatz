---
name: theory/models_computation/L9553_dyadic_deficit_depth
desc: "A cumulative dyadic image-rank deficit bound supplies logarithmic depth without requiring sub-unit counting error."
tags: []
sources: []
id: L9553
statement: |
  For the positive 3x+1 shortcut map let E_m(Y) be the maximal escaping
  images of L9548, N_m(Y)=|E_m(Y)|, and H(Y) the maximum first exit time,
  with H=0 for the empty forest. Then H(Y)<=m+N_m(Y) for every m>=0.
  Fix integers q0>=1, b>=1 and real B,K>=0. Set
  delta_b(q)=max_{m>=0}(N_(m+b)(2^q)-N_m(2^(q-1)))_+.
  If sum_{r=q0+1}^q delta_b(r)<=B(q-q0)+K for every q>=q0, then
  H(2^q)<=(b+B)(q-q0)+N_0(2^q0)+K. Consequently
  D(y)<=(b+B)log2(y)+O(1) at divergent endpoints. The antecedent is not asserted.
status: proved
tier: 0
depends_on: ["L9548"]
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:27:10Z
---

# theory/models_computation/L9553_dyadic_deficit_depth

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9553_dyadic_deficit_depth/_proof|_proof]]: A cumulative dyadic image-rank deficit bound supplies logarithmic depth without requiring sub-unit counting error.

***

Author-recorded theorem, tier 0. The [[theory/models_computation/L9553_dyadic_deficit_depth/_proof|proof]] gives the complete argument. The [[research/record_depth_duality/escaping_images/evidence/_index|shared executable evidence]] checks its finite interfaces and witnesses; it is not independent review or an asymptotic proof.


**Dependency role.** [[theory/models_computation/L9548_escaping_image_depth/_index|L9548]]
identifies the image with ancestry height and embeds actual subrecord paths
at divergent endpoints in the full escaping forest.


## Roadmap


The implication is complete at author standing. The antecedent is the open
[[theory/models_computation/L9558_dyadic_deficit_budget/_index|dyadic deficit budget]].
The [[research/record_depth_duality/escaping_images/dyadic_comparison|complete consumer]] also requires matching FAST.
