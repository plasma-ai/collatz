---
name: theory/g0_cycles/shifted_gcd/L2736_normalized_difference_bound/_refutation
title: "A closed counterexample to the normalized size recipe"
desc: "Author-recorded argument for L2736, with its hypotheses and limitations."
tags: []
sources: []
created: 2026-10-27T10:24:13Z
updated: 2026-10-27T10:24:13Z
---

# A closed counterexample to the normalized size recipe

***

Take

    (1,3,1,1,5,1,1,1,5,1,1,3,1,1,1,1,1,3,1,1,1,
     1,1,1,1,1,3,1,1,1,3,1,3,1,1,1,1,5,1,1,1).

Again K=41, E=65, H=2, D=q=420491770248316829 and tau=1. The evidence
reconstructs all distinct positive odd ordinary numerators, verifies minimum
above q, coprimality with q, and every adjacent and closing row. Over all
individually stripped values and all their nonzero stripped pair differences,

    B_core=141020520918489197,
    M B_core=423061562755467591>D.

Thus replacing raw differences by normalized differences does not give a
uniform certificate. On this same word the least raw difference is
30050451933363223, whose product with three is less than D. The target has
rho=3/D<1, and the union of the recipes succeeds. The scope of the refutation
is exactly the standalone normalized recipe. Its witness is retained with the
shared exact evidence; the refutation has author standing only.
