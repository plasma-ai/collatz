---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/experiments
desc: |
  Actual paid pairs, full-fiber lifts and exact binary metrics give
  finite source tests without a cofinal extrapolation.
tags: []
sources: []
created: 2026-10-27T20:02:51Z
updated: 2026-10-27T20:02:51Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/experiments

All tables are finite computations reconstructed by
[the evidence entry point](evidence/_index.md). A row's margin is
V-log2(C/g), where C is its complete coefficient cost, g its actual
image gcd and V its primitive guaranteed value order. A pair's margin
is the smaller of its two margins. Printed decimals are rounded;
the integer floor thresholds are certified by exact cross multiplication.
These data establish no asymptotic bound.

## Paid two-row image sections

For the literal Thue schedule d_j=1+j+t_j and unit gaps, each retained
pair is checked directly against the source. The raw mode uses L=2D.
The coupled mode uses L=2D-2 and imposes only the two equations
B(1)=B(-1) and 5B(-1)-6B'(1)-6A'(1)-3A(-1)=0. It does **not** impose
A(1)+B(1)=0 and is not the full three-equation K=2 boundary system.

| D | Raw paid pair | Coupled paid pair |
|---:|---:|---:|
| 32 | 20.718798 | 19.863829 |
| 64 | 37.430154 | 37.629424 |
| 96 | 55.925176 | 56.728529 |
| 128 | 66.227116 | 69.129744 |
| 160 | 87.414060 | 85.021352 |
| 192 | 103.790715 | 102.444523 |
| 256 | 132.034290 | 130.042786 |

For each nonsingular actual pair, its integer image I is replaced for
search by the 2-primary image M. The full rational inverse I^(-1)G is
charged. Odd denominator clearing and every subsequent row operation
are applied to the original polynomials, and the final gcd and precision
are recomputed. This is L3305's two-row case, not a cost-free inverse.

At raw contact 2D, the polynomial determinant is kappa Z^(2D).
At the initial depth d and clearing degree D the image determinant is
3^d 2^(d+2D) kappa, up to sign. The actual polynomial witnesses retained
with the evidence verify this monomial property. With L=2D-J the
determinant instead can be Z^L times a degree-J polynomial; its evaluation
can vanish, so rank must be checked.

In the weighted-median coordinates of L3305, the raw real center has
alpha<0, so (u,v)=(1,-alpha) has positive coordinates and avoids positive
roots. This does not give a cheap integral form. Its primitive slope
denominators have respectively 67,159,268,370,496,627,906 bits in these
seven tests. The transverse norm parameter A grows strongly, while the
observed B remains much smaller. Neither observation is a cofinal law;
the exact source coordinates of the center can also have even denominators.

## Full source fibers

The complete source of contact L=2D-J has rank J+2 in the tested Thue
cases. The implementation computes its entire image kernel, minimizes
the real 2-norm over each fiber, and approximates the kernel coefficients
with a certified odd denominator. It checks a full graph error less
than one before clearing, actual source contact, images, cost and gcds.

| D | J=0 | J=2 | J=4 | J=8 |
|---:|---:|---:|---:|---:|
| 32 | 20.718798 | 20.399199 | 21.776627 | 20.474938 |
| 64 | 37.430154 | 39.280335 | 39.446450 | 39.200280 |

The full test also includes D=16,24,48. This is a modest finite
improvement, not a proved rate. The original h=4 phase source, with
its complete prefix at anchor 4(m-2), gives J=0 margins
15.172865,22.967944,44.675142,68.292916,125.738442,196.087988 for
m=3,4,6,8,12,16. Releasing two contact coefficients does not consistently
improve these values.

## The common-precision metric

For the complete graph, the rational Gram computation and exact binary
Gauss reduction give L3306's sufficient margin
V0-(1/2)log2(Nb). Here V0=L+o+e+d uses only unconditional formal contact.

| Thue degree D | J=0 metric margin | J=8 metric margin |
|---:|---:|---:|
| 16 | 4.034618 | 5.277758 |
| 32 | 9.672859 | 11.519627 |
| 64 | 21.624531 | 24.988000 |
| 128 | 43.059697 | 51.713826 |

For the original h=4 phase, m=3,4,6,8,12,16 gives
9.683845,17.133520,38.182478,61.097345,118.466712,188.455930.
The output reconstructs the exact reduced rational matrix, unimodular
change and image basis. Integer threshold checks use rational squares,
not floating logarithms. The gap is the cofinal bound on b, not the
ability to compute b on these finite cuts.

At the seed-27 original bank Y=28, every tested rank-two metric satisfies
2^(2V0)<=28^2 N b. At the seed-seven and positive cyclic banks the tested
images have rank one. No zero form is counted as an escaping direction.

## A vanishing third channel

For R=(1+Z)Phi+(Z-1)Phi(-Z), solve the full integer source
B Phi+(3Z-2) C R-A=O(Z^L), with all three degrees at most D.
The C term vanishes at 2/3. The explicit experimental norm is
3^d N_D(B)+2^d N_D(A)+32N_D(C), not an asserted identification with
the expanded-residual coefficient norm. Contact gives precision L+d.

For L=floor(14D/5), degrees 8,12,16,24,32,48,64 have image ranks
0,0,2,1,2,2,2. Full-fiber pair margins at the rank-two cuts are
6.656969,13.830803,26.410311,35.626194. Thus extra source dimension
can disappear into the exact image kernel. This source has not
outperformed the ordinary source at the shared tests.

The matched minus-three control uses uY-v at Y=4. The plus-five
control uses 5Z-2 and its own literal series 7/(1-8Z^2), also at Y=4.
Both retain rank-one root images in the tested degrees 8 and 12.
The seed-seven control retains Y=8, equivalently the original
exit x=27M-1=26 at M=1.
