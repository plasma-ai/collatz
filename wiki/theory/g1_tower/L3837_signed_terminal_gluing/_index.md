---
name: theory/g1_tower/L3837_signed_terminal_gluing
desc: An exact signed subtotal-to-full-row norm ratio retains the terminal coefficient, endpoint cofactor and local outside gcd.
tags: []
sources: []
id: L3837
statement: |
  Write out_q(n)=|n|/(2^v2(n) q^vq(n)). For an integer zero
  relation with nonzero coordinates, let g be its full gcd,
  H=max_i |x_i/g|, W=product_i out_q(x_i/g), R=H/W and
  Phi=log2(R). Nondegenerate means no nonempty proper zero subsum.
  For q in {3,5}, let nonzero signed integers x_1,...,x_k,C,
  k>=2, have S=sum x_i!=0 and z=S+C!=0. First divide their full
  gcd so gcd(x_1,...,x_k,C)=1. Put h=gcd(x_i),
  M0=max(|S|,|x_i|), M1=max(|z|,|C|,|x_i|).
  Then R_full/R_subtotal=(M1/M0)h out_q(S)/
  [out_q(h)^(k+1)out_q(C)out_q(z)], where the two norms are computed on
  (x_1,...,x_k,C,-z) and (x_1,...,x_k,-S) respectively.
  The subtotal height is at most twice the full height; full
  nondegeneracy implies subtotal nondegeneracy. If additionally
  vq(z)=0 and 0<b=v2(C)<N=v2(z), put c=vq(C), D=out_q(C),
  E=out_q(z), d=out_q(h). Then
  R_full<=R_subtotal [2^(N-b)/D+2q^c/E]/d^k.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:30:00Z
updated: 2026-10-27T15:36:57Z
---

# theory/g1_tower/L3837_signed_terminal_gluing

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3837_signed_terminal_gluing/_proof|_proof]]: Proof and scope of L3837.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
only the statement above; it supplies no proof of L527 and no independent
verification of an imported arithmetic theorem.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/_index|joint transport sketch]] explains the role of
this result and the remaining support-dependent norm-loss gap.
The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/evidence/_index|finite evidence]] checks the stated algebraic
identities, retained integer examples and controls, within its declared domains.

## Roadmap

The signed gluing formula is complete. Common-phase removal addresses a raised terminal phase; a growing cascade still needs its intermediate outside prices.
