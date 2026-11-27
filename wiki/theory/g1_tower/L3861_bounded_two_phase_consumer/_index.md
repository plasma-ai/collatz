---
name: theory/g1_tower/L3861_bounded_two_phase_consumer
desc: Both output phases admit an exact bounded weighted optimizer after a chosen endpoint cofactor is captured.
tags: []
sources: []
id: L3861
statement: |
  Let q be 3 or 5, Z=2^N u with N>=1, u positive and prime to 2q,
  and let A_max,B_max be nonnegative integers. For each nonzero triple
  (s 2^a q^b,Z-s 2^a q^b,-Z), s in {-1,1}, 0<=a<=A_max,
  0<=b<=B_max, divide by the full gcd and set R=H/W using all
  outside-{2,q} parts. The maximum R^64/H is obtained by this finite
  reduction. At b>0 and a!=N, retain the positive-sign q powers nearest
  real balance, clipped to the b window; negative signs are dominated.
  Past the first a>N with 2^a q>=Z no larger a is needed for b>0.
  At a=N inspect all b>0 and both signs. At b=0 retain the exponent
  window ends and clock N, and, in every q-adic root class
  2^a=s Z modulo q^L, retain its members nearest log2 Z for s=1
  or N for s=-1, clipped to the window; skip the zero residual and
  retain its nearest class neighbors. Include the level-zero class.
  The root classes have period (q-1)q^(L-1) and lift uniquely.
  All comparisons can be decided by integers. This is a bounded family
  result, not an optimum over arbitrary signed matrices or all heights.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:51:57Z
---

# theory/g1_tower/L3861_bounded_two_phase_consumer

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3861_bounded_two_phase_consumer/_proof|_proof]]: Proof and exact scope of L3861.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes the stated scope. No independent verification or proof of L527 is asserted.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/coupled_columns/_index|coupled-column argument]] states how this result changes the paid-transport construction and which cofinal inputs remain open. Its [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/coupled_columns/evidence/_index|executable evidence]] reconstructs the finite witnesses and control charts; the general assertions rest on the written proof.

## Roadmap

The stated result is complete at author standing. The cofinal complete-norm and ranked-support estimates remain open in the linked research argument.
