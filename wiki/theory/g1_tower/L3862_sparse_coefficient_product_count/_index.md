---
name: theory/g1_tower/L3862_sparse_coefficient_product_count
desc: An elementary product-height count bounds all sparse row configurations without asserting equidistribution of survivors.
tags: []
sources: []
id: L3862
statement: |
  For m>=1 and L>=0 let Q_m(L) count positive integer m-tuples with
  product at most 2^L. For every t>0,
  Q_m(L)<=2^((1+t)L)(1+1/t)^m. If L>0, then
  log2 Q_m(L)<=L+m log2(e(1+L ln(2)/m)); Q_m(0)=1.
  For real K>=1 and integers N>=m>=1, P>=m, consequently positive
  rows with source coefficient C_0<=K, binary
  positions 0=b_1<...<b_m<N, phases P>=p_0>...>p_m=0,
  and product C_i<=2^L have at most
  floor(K) binom(N-1,m-1) binom(P+1,m+1) Q_m(L)
  configurations before imposing any endpoint divisibility. If P and L
  are O(N), the logarithm is at most
  L+3m log2(eN/m)+O(m+log N)+log2 K, with constants depending
  on the stated linear bounds. This counts all configurations, not
  their number in a specified residue class.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:51:57Z
---

# theory/g1_tower/L3862_sparse_coefficient_product_count

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3862_sparse_coefficient_product_count/_proof|_proof]]: Proof and exact scope of L3862.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes the stated scope. No independent verification or proof of L527 is asserted.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/coupled_columns/_index|coupled-column argument]] states how this result changes the paid-transport construction and which cofinal inputs remain open. Its [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/coupled_columns/evidence/_index|executable evidence]] reconstructs the finite witnesses and control charts; the general assertions rest on the written proof.

## Roadmap

The stated result is complete at author standing. The cofinal complete-norm and ranked-support estimates remain open in the linked research argument.
