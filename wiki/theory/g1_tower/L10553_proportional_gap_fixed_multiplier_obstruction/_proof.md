---
name: theory/g1_tower/L10553_proportional_gap_fixed_multiplier_obstruction/_proof
desc: "Only rational multipliers preserve the relevant full descent spaces."
tags: []
sources: []
created: 2026-10-28T22:35:00Z
updated: 2026-10-28T22:35:00Z
---

# theory/g1_tower/L10553_proportional_gap_fixed_multiplier_obstruction/_proof

***

Write c=sum_{j=0}^{19}c_j t^j. For each rational basis vector A_i of
the domain, preservation of descent gives the five rational equations

    sum_j c_j [pi(t^(j+e) A_i)-pi(t^e)pi(t^j A_i)]=0.

For preservation of W also impose pi(cA_i)=0. The evidence constructs K5
and W as exact rational kernels and checks each returned basis by matrix
multiplication. In all three multiplier systems the c0 column is zero and
the remaining nineteen columns have rank nineteen. Explicit nonzero minor
determinants, in the stated order, are469860614144,-315746332704768 and
143307487313920. The evidence reconstructs their row selections and
checks the exact determinants. Thus each multiplier space is Q.

For nonrational c, W intersect c^-1 K5 is a proper rational subspace
of W. A finite union of proper subspaces cannot cover W over Q.
Choose a nonzero A outside all the subspaces in a proposed finite pool.
Its rational multipliers have projection zero, and its other listed
multipliers fail descent. This disproves the universal finite-pool repair.

The source image has full rational span F^3. Any rational A in W can be
completed with B coordinates having projected C zero and scaled by an
integer into that actual source image. Thus the obstruction is compatible
with actual integral source directions. Their norms are not controlled;
the conclusion does not exclude a cheap multiplier on a particular family
of short sources, or a pool whose size or height grows with h.
