---
name: theory/g1_tower/L3838_joint_common_phase_price
desc: A three-group signed row has a uniform arithmetic upper bound in its intrinsic comparison height, with arbitrary removable common phase.
tags: []
sources: []
id: L3838
statement: |
  Write out_q(n)=|n|/(2^v2(n) q^vq(n)). For an integer zero
  relation with nonzero coordinates, let g be its full gcd,
  H=max_i |x_i/g|, W=product_i out_q(x_i/g), R=H/W and
  Phi=log2(R). Nondegenerate means no nonempty proper zero subsum.
  For q in {3,5}, N,b>=1, E>0 odd prime to q, and W,D nonzero
  odd integers prime to q, let h,r>=1, s=min(h,r), T=2^N E,
  U=q^(h-s)W, V=2^b q^(r-s)D, L=U+V,
  A=q^s U, C=q^s V, B=T-q^s L. Let g=gcd(U,V), e=gcd(g,E),
  M=max(T,|A|,|B|,|C|), Mc=max(|U|,|V|,|L|), Hc=Mc/g.
  The full (A,B,C,-T) and comparison (U,V,-L) rows are nondegenerate,
  with gcds e and g. Exactly R_full/R_comparison
  =(M/Mc)out_q(L)/|B| * e^3/(E g^2).
  If q^s|L|>=2T, Phi_full<=Phi_comparison+1+log2(e^3/(E g^2)).
  Otherwise H_full<=3T Hc. In both regimes q^s Hc<=2H_full.
  Using Evertse (1984), Theorem 2 at fixed dimension, for every
  epsilon>0 there is C_q(epsilon) such that uniformly in all parameters
  Phi_full<=epsilon(log2(T)+log2(Hc))+C_q(epsilon).
  Consequently log2(T)+log2(Hc)=O(n) implies Phi_full<=o(n),
  even if the removed common phase or the full height is unbounded.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:30:00Z
updated: 2026-10-27T15:36:57Z
---

# theory/g1_tower/L3838_joint_common_phase_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3838_joint_common_phase_price/_proof|_proof]]: Proof and scope of L3838.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
only the statement above; it supplies no proof of L527 and no independent
verification of an imported arithmetic theorem.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/_index|joint transport sketch]] explains the role of
this result and the remaining support-dependent norm-loss gap.
The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/evidence/_index|finite evidence]] checks the stated algebraic
identities, retained integer examples and controls, within its declared domains.

## Roadmap

The intrinsic-height upper bound is proved. The actual H1 operation must preserve the original linear margin at a support-dependent cost; this is still open.
