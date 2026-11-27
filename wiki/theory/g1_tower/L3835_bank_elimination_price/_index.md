---
name: theory/g1_tower/L3835_bank_elimination_price
desc: Eliminating one integer bank gives an exact outside-content price for nonliteral phase changes and an accumulated bound at summed linear comparison height.
tags: []
sources: []
id: L3835
statement: |
  Write out_q(n)=|n|/(2^v2(n) q^vq(n)). For an integer zero
  relation with nonzero coordinates, let g be its full gcd,
  H=max_i |x_i/g|, W=product_i out_q(x_i/g), R=H/W and
  Phi=log2(R). Nondegenerate means no nonempty proper zero subsum.
  For q in {3,5}, let Y,Y' be nonzero odd integers and h,K>=1
  with q^h Y'-Y=2^K Q, Q!=0. For the full three-coordinate relation
  (q^h Y',-Y,-2^K Q), write its gcd as q^delta d, gcd(d,2q)=1,
  a=v2(Q), b=vq(Q), M=max(q^h|Y'|,|Y|,2^K|Q|), and
  eta=log2(M/(2^K|Q|)). Then
  Phi=K+a+log2(q)(b-delta)+eta+2log2(d)
  -log2(out_q(Y))-log2(out_q(Y')).
  Using Evertse (1984), Theorem 2 at fixed dimension, for every epsilon>0
  there is C_q(epsilon) such that
  log2(out_q(Y))+log2(out_q(Y')) >= K-epsilon log2(H)-C_q(epsilon).
  Consequently j=o(N) comparisons with sum K_i=N and
  sum log2(H_i)=O(N) satisfy sum log2(out_q(Y_i'))
  >=N-sum log2(out_q(Y_i))-o(N). The hypothesis is on the sum
  of comparison heights, and the conclusion concerns their per-comparison product.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:30:00Z
updated: 2026-10-27T15:36:57Z
---

# theory/g1_tower/L3835_bank_elimination_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3835_bank_elimination_price/_proof|_proof]]: Proof and scope of L3835.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
only the statement above; it supplies no proof of L527 and no independent
verification of an imported arithmetic theorem.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/_index|joint transport sketch]] explains the role of
this result and the remaining support-dependent norm-loss gap.
The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/evidence/_index|finite evidence]] checks the stated algebraic
identities, retained integer examples and controls, within its declared domains.

## Roadmap

No gap remains in the stated price. A useful complete-row transport must still account for shared corrections and their joint norm.
