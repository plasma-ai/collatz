---
name: theory/g1_tower/L3690_proportional_gap_reverse_adjacent_pair
desc: "Adjacent reverse contacts supply independent original-bank outputs with exact dyadic determinant and paid odd lifts."
tags: []
sources: []
id: L3690
statement: "For p>=q>=1,m>=p+q+2, take the two fully primitive standard reverse outputs of numerator degrees p and p+1. With w=m-p their determinant has exact dyadic order K=alpha(w-1)+qD(w-1); the first output has strictly larger bank valuation and the second has exact valuation K. Both leading coefficients are odd. Their Z-span has determinant 2^K O, O odd, and odd saturation exactly L_K(rho)={(u,v):u rho-v=0 mod2^K}; O times every vector of L_K(rho) has an integral lift in the span. Full primitive reduction cancels this odd cost, while any common two-content lowers value and height equally. No cofinal second-minimum bound is asserted."
status: proved
tier: 0
depends_on:
- L3688
- L3681
created: 2026-10-28T03:45:00Z
updated: 2026-10-28T03:55:13Z
---

# theory/g1_tower/L3690_proportional_gap_reverse_adjacent_pair

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3690_proportional_gap_reverse_adjacent_pair/_proof|_proof]]: Adjacent reverse contacts supply independent original-bank outputs with exact dyadic determinant and paid odd lifts. Proof and scope.

***

**Standing.** Author-recorded, tier 0. No independent verification or fixed-tape exclusion is claimed.

[[theory/g1_tower/L3690_proportional_gap_reverse_adjacent_pair/_proof|Proof, hypotheses and limitations]].

**Dependencies.** [[theory/g1_tower/L3688_proportional_gap_reverse_exact_value/_index|L3688]], [[theory/g1_tower/L3681_proportional_gap_odd_saturation/_index|L3681]]. Their roles are identified in the proof.

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|Exact finite evidence]] reconstructs the retained cases; it proves no cofinal height bound.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/projective_image|Ordinary pair size remains the missing input]]. Two independent forms cannot both vanish at the same M, but exact index does not bound the second minimum.
