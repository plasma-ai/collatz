---
name: theory/g1_tower/L3849_source_path_consumer
desc: Exact negative-node elimination and interval source-path prices, with an actual non-prefix improvement.
tags: []
sources: []
id: L3849
statement: |
  All logarithms are base two. For a nonzero integer n, out(n) removes
  all factors of 2 and 3 from |n|. Include the negative endpoint in every
  integer zero relation, divide all coordinates by their full gcd, and put
  H=max absolute coordinate, W=product of outside parts, R=H/W, Phi=log R.
  All local three-coordinate relations used by an upper premise are nonzero.
  The statements below are algebraic; no asymptotic estimate is inferred
  from a finite check.

  For a positive primitive strict row and a binary tree, every toll-only
  node has Phi_v=-log(out(a_v/g_v)out(b_v/g_v))<=0.
  Writing D_path=Phi_original-sum_source_path Phi_v and
  S_path=sum_source_path log H_v gives exactly
  D_path=J+sum_off_path Phi_v. Conditional on a fixed three-coordinate
  upper bound, Phi_original<=epsilon S_path+D_path+r C_3(epsilon).
  For consecutive prefix indices i<j, write
  P_j-P_i=2^bi 3^p_(j-1)c_ij and g_ij=gcd(u_i,u_j).
  Then R_ij=2^(bj-bi)g_ij^2/(u_i c_ij),
  H_ij=2^(bj-bi)u_j/g_ij; products over a partition give the exact
  source-path norm and height products. The minimum D over interval paths
  is computable by an exact quadratic dynamic program. The positive actual
  seed-135 row 2^17=111537+1215+1296+1152+7680+8192 has a non-prefix
  path whose norm product is 341/149 times the best interval product;
  it also improves the weighted price at epsilon=1/4 with equal node count.
status: proved
tier: 0
depends_on: [L3842, L3848]
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T21:35:44Z
---

# theory/g1_tower/L3849_source_path_consumer

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3849_source_path_consumer/_proof|_proof]]: Proof and exact scope of L3849.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
states the hypotheses, complete prices, and finite scope. No independent
verification or proof of L527 is asserted.

**Dependency roles.** [[theory/g1_tower/L3842_coherent_packet_tree/_index|L3842]] supplies the full positive-tree norm identity and its signed-height qualification; [[theory/g1_tower/L3848_matched_subtotal_prices/_index|L3848]] supplies the scoped whole-tree floor that must be distinguished from this consumer.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/_index|paid-consumer argument]] explains the remaining
cofinal weighted bound and original-source obligations. Its
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/evidence/_index|executable evidence]] reconstructs the finite
witnesses and both control charts.

## Roadmap

The stated algebraic result is complete at author standing. The cofinal
weighted upper consumer and signed source-rank theorem remain open.
