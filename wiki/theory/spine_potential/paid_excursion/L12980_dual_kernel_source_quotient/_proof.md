---
name: theory/spine_potential/paid_excursion/L12980_dual_kernel_source_quotient/_proof
title: "L12980: Full source quotient from a two-dimensional kernel"
desc: "Author argument for the stated scope of L12980."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12980: Full source quotient from a two-dimensional kernel

***

Let Delta_A be the gcd of all h by h minors of A. The exterior product
of its rows is proportional to the dual exterior product of a rational
kernel basis. Dividing the latter's integral coordinates by their common
gcd makes it primitive, so the absolute proportionality factor is exactly
Delta_A. This conclusion does not assume that the chosen kernel basis
spans the saturated integer kernel.

Deleting column j gives a cofactor vector with coordinates, up to a
common sign, Delta_A W_jk. For g_j>0 its content is Delta_A g_j and its
primitive relation is W_jk/g_j. Its source is T_j/g_j. For g_j=0 all
cofactors vanish, so the corresponding subset contributes zero.

The maximal minors of [A;X] are, up to sign, Delta_A T_j. The ratio of
its full determinantal divisor to that of A is the image generator of X
on ker_Z A. Thus nu=gcd_j T_j, and every restricted primitive source is
an integer multiple of nu. In particular Q>=1 after weighting the squares
of these actual quotients on their nonzero-source support.

Apply the full weighted Cauchy--Binet identities of L12959. Every full
carry minor has squared factor Delta_A^2 W_jk^2; every source minor has
squared factor Delta_A^2 T_j^2; and each content weight has factor
Delta_A^2 g_j^2. Divide all three sums by
Delta_A^2 product_j z_j. The remaining sums are exactly the displayed
Dtilde, Ntilde and Mtilde. The source support in M is retained, not enlarged
to all subsets. Their ratios give the full R,Q,E identities.

For computation, C=B^T diag(1/z_j)B and s=B^T X have dimension two.
The complete reserve is s^T C^(-1)s, independent of basis saturation.
Clearing B C^(-1)s gives the actual primitive source relation. The same
small-kernel reserve formula works in any kernel dimension, but the
specific dual sums above are the two-dimensional formula. They compute
energy; they do not bound it for positive native orbits.
