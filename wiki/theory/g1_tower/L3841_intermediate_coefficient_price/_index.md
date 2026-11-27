---
name: theory/g1_tower/L3841_intermediate_coefficient_price
desc: On one fixed actual cycle prefix, composing two complete comparisons has an unbounded intermediate outside coefficient price.
tags: []
sources: []
id: L3841
statement: |
  In this claim q=3.
  Write out_q(n)=|n|/(2^v2(n) q^vq(n)). For an integer zero
  relation with nonzero coordinates, let g be its full gcd,
  H=max_i |x_i/g|, W=product_i out_q(x_i/g), R=H/W and
  Phi=log2(R). Nondegenerate means no nonempty proper zero subsum.
  For each integer d>=3, let L=3^d-4. Start from the fixed positive
  shortcut cycle prefix, normalized as 16=9+3+4. The two original
  toll transfers a=3^d-3 and beta=4 produce
  (A,B,C)=(3^(d+1),28-3^(d+1),-12), still summing to 16.
  The full relation, inside comparison (3^d,-4,-L), and boundary
  comparison (3L,16-3L,-16) are primitive and nondegenerate.
  Their complete ratios satisfy R_full=L R_inside R_boundary,
  or Phi_full=Phi_inside+Phi_boundary+log2(L).
  The omitted intermediate price is therefore unbounded with just two
  transfers and one fixed original positive integer. No constant per
  transfer can replace it without additional hypotheses.
status: proved
tier: 0
depends_on: [L3839]
created: 2026-10-27T15:30:00Z
updated: 2026-10-27T15:36:57Z
---

# theory/g1_tower/L3841_intermediate_coefficient_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3841_intermediate_coefficient_price/_proof|_proof]]: Proof and scope of L3841.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
only the statement above; it supplies no proof of L527 and no independent
verification of an imported arithmetic theorem.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/_index|joint transport sketch]] explains the role of
this result and the remaining support-dependent norm-loss gap.
The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/evidence/_index|finite evidence]] checks the stated algebraic
identities, retained integer examples and controls, within its declared domains.

**Dependency roles.** [[theory/g1_tower/L3839_coupled_phase_transport/_index|L3839]]
supplies the original-column transfer operation used to lift the constructed
relation while preserving its integer source and endpoint.

## Roadmap

The omitted-price counterfamily is complete. A credible composition theorem must bound the net intermediate outside price using the actual ordered source row.
