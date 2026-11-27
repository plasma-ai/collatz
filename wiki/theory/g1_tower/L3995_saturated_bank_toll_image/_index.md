---
name: theory/g1_tower/L3995_saturated_bank_toll_image
desc: "Saturation determines the exact nondegenerate image of a bank-pulled toll kernel and strengthens its height lower bound."
tags: []
sources: []
id: L3995
statement: |
  Let r>=2, N>=0, C1 odd, a,b in Z^r with a1=1,b1=0,
  C=C1*a+2^N*b, and gb=gcd(b2,...,br)>0. Put gC=gcd(C1,gb).
  Then {a dot lambda:lambda in Z^r,C dot lambda=0}
  is exactly 2^N*(gb/gC)Z. For positive composed reset tolls,
  with a_t=3^(S_t-S_1), N=N_1 and
  Dstar=max_(t<r) 2^(N_t-N_1)C_tr/3^(S_r-S_t), every such
  lambda with a dot lambda nonzero satisfies
  ||lambda||_1 >= (gb/gC)C_r/(a_r Dstar).
  The image need not be 2^N Z: C=(1,75),a=(1,27),N=4 gives 48Z.
  No cofinal small-height or arbitrary-H1 selection is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T10:20:00Z
updated: 2026-10-29T10:39:08Z
---

# theory/g1_tower/L3995_saturated_bank_toll_image

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3995_saturated_bank_toll_image/_proof|_proof]]: Unimodular image formula, exact norm inequality and the scope of the retained finite minima.

[[theory/g1_tower/L3995_saturated_bank_toll_image/evidence/_index|evidence/]]: Rebuild the saturated toll image, exact rank-two minima and literal finite coprime banks.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) uses
integer unimodular reduction and exact complete-toll composition.
It imports no Subspace theorem or new logarithmic estimate.

The [evidence](evidence/_index.md) reconstructs saturated kernels,
exact three-anchor minima and positive finite coprime realizers.
The nine exact minima fail the tested small-height allowance;
this does not bound every dimension or every H1 orbit.

## Roadmap

The image and norm bounds have no open proof step. A whole-orbit
argument still needs a cofinal fixed-integer coefficient or gcd
selection, together with the precise hypotheses of its consumer.
