---
name: theory/g1_tower/L11703_short_pair_shape_obstruction/_proof
desc: |
  A small vector in the ternary kernel makes two comparable short
  directions have the same unit image and a large planar shape loss.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L11703_short_pair_shape_obstruction/_proof

***

Use the full binary head-zero lattice Lambda_0 and exact beta_j of
[[theory/g1_tower/L11700_binary_triangular_profile/_index|L11700]]. Its
weighted determinant satisfies

    (1/n)log2(det(Lambda_0) product_(j=1)^n w_j)
       =(6-11alpha/3)r^2+O(r^(3/2)).                  (1)

To verify the leading term, replace beta_j+log2 w_j by

    (8-5alpha)rj+(alpha-3/2)j^2+O(r^(3/2)+r).

The error is uniform in 1<=j<=2r. The square-root terms and B terms
are O(r^(3/2)), and taking max with zero in beta changes the displayed
approximation by at most that order. Summing j and j^2 proves (1).

Let M=3^G and K={z in Lambda_0:ell(z)=0 modulo M}. The quotient has
order M, since ell is onto. The elementary weighted-box pigeonhole
argument applied to K gives a nonzero z with

    W(z)<=2n [M det(Lambda_0) product_j w_j]^(1/n),
    log2 W(z)<=(6-11alpha/3)r^2+O(r^(3/2)).            (2)

Indeed a box of integer points with side lengths 2(D product w)^(1/n)/w_j
has more than D points, where D=det K; two points agree modulo K.
Their nonzero difference proves the bound. The factor M costs only
alpha G/n=O(r), and is fully included.

Choose a whole-basis unit vector v from
[[theory/g1_tower/L11702_bounded_binary_basis_phase/_index|L11702]].
It has W(v)<=(n+1)R/2 and is primitive as a member of Lambda_0. If z
were collinear with v, then z=t v for an integer t. Its ternary-neutral
condition would force M|t, and hence

    log2 W(z)>=alpha G+log2 W(v)
                >=alpha*r^2/2-O(r^(3/2)),             (3)

by the lower norm bound of L11700. This contradicts (2) for all large r:
alpha/2>6-11alpha/3 follows from 3^25>2^36. Thus v,z are independent.
Also W(z)<=R eventually, because

    (10-6alpha)-(6-11alpha/3)=4-7alpha/3>0,

using 3^7<2^12.

Put V0=W(v), Z=W(z), choose k=floor(2V0/Z)+3, and define

    v'=v+kz, w'=v+(k+1)z.

Both ell-values equal ell(v) modulo M, and hence are units. The triangle
inequality and kZ>2V0+2Z show

    W(v'),W(w')<=7(V0+Z)<=10(n+1)R,
    1/7<=W(v')/W(w')<=7.                              (4)

They are independent because v,z are independent. Their correction
lattice contains (1,-1). With U=W(v'), V=W(w') its shortest weighted
Euclidean length therefore satisfies lambda^2<=U^2+V^2<8UV. Since the
weighted determinant is MUV,

    log2(sqrt(MUV)/lambda)>(log2 M)/2-3/2
                                >=alpha G/2-2.        (5)

This has positive quadratic leading coefficient alpha/4. In particular
it is not o(r^2). It also exceeds the leading margin (2-alpha)/4 of
L11702, since alpha>1.

The statement concerns the diagonal cost |x|U+|y|V used to pay a planar
correction. It is not a lower bound on W(a+xv'+yw'), which can benefit
from cancellations, and it is not a lower bound for the specified target
under a different pair. The useful repair is selection of a suitably
shaped pair or direct pricing of that actual target, not a universal
shape claim about all short directions.
