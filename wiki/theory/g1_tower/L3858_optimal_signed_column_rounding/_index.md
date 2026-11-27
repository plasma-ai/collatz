---
name: theory/g1_tower/L3858_optimal_signed_column_rounding
desc: Exact rational-to-integer rounding in retained columns gives the sharp continuous signed mass plus an explicit suffix-gcd price.
tags: []
sources: []
id: L3858
statement: |
  Let t_1,...,t_m be nonzero signed integers, m>=1, d_i=gcd(|t_i|,...,|t_m|),
  and B=sum_(i<m)(d_(i+1)/d_i)|t_i|. If rational beta_i satisfy
  V=sum beta_i t_i in d_1 Z, there are integers c_i with sum c_i t_i=V
  and sum |c_i-beta_i||t_i|<=B. The constant one is sharp.
  For a nonzero source X_0 and integer outputs Y_0,...,Y_(r-1), r>=1,
  with sum Y_j=X_0+sum t_i and d_1 dividing Y_j for j>0, retain the
  source column (1,0,...,0) and require every toll column to sum to one.
  Put R_0=Y_0-X_0, R_j=Y_j for j>0, and
  M_cont=|X_0|+max(sum |t_i|,sum |R_j|). This is the exact minimum
  expanded mass among real coefficient matrices. The minimum among integer
  coefficient matrices satisfies M_cont<=M_min<=M_cont+2(r-1)B.
  For positive inputs and two outputs (A,z-A) with any integer A,
  z=X_0+sum t_i, this is
  z+2 dist(A,[X_0,z])<=M_min<=z+2 dist(A,[X_0,z])+2B.
  The additive factor two is asymptotically sharp for general two-output
  positive-column data. The mass assertion does not assert a cofinal
  complete-norm defect bound or a ranked-support assignment.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:51:57Z
---

# theory/g1_tower/L3858_optimal_signed_column_rounding

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3858_optimal_signed_column_rounding/_proof|_proof]]: Proof and exact scope of L3858.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes the stated scope. No independent verification or proof of L527 is asserted.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/coupled_columns/_index|coupled-column argument]] states how this result changes the paid-transport construction and which cofinal inputs remain open. Its [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/coupled_columns/evidence/_index|executable evidence]] reconstructs the finite witnesses and control charts; the general assertions rest on the written proof.

## Roadmap

The stated result is complete at author standing. The cofinal complete-norm and ranked-support estimates remain open in the linked research argument.
