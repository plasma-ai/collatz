---
name: theory/g2_divergence/L4332_saturated_overlap_precision/_proof
title: Full content and charged precision in saturated overlap kernels — proof
desc: |
  Exact argument, hypotheses, integrality and control scope.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Full content and charged precision in saturated overlap kernels — proof

***


Write delta(A) for the gcd of maximal minors of a full-row-rank integer
matrix A; if a specified row-augmented matrix has deficient row rank,
use zero for that gcd. No orbit hypothesis is needed for the algebra.
For the application, C consists of the common-square leading constraint
and the evaluated rows at shifts zero through r, all at one ordinary
source z. Removing dependent constraints or dividing a constraint by
its coordinate gcd preserves its integer kernel.

## Saturation, minors and full content

Column swaps and two-column Bezout operations put C into CU=[H 0],
where U is integer unimodular and H is nonsingular. Its last n-m
columns K lie in ker_Z C. Conversely, for an integer kernel vector w,
U^(-1)w is integral and its first m coordinates vanish because H is
nonsingular. Hence K is a full integer basis. Moreover |det H|=delta(C),
as unimodular column operations preserve the maximal-minor gcd.

When n=m+1, the signed maximal minors p_i satisfy Cp=0 by Laplace
expansion. Dividing by their gcd gives the primitive kernel generator.
Appending f or g to C and expanding the last row shows, up to the
same sign in both coordinates,

    Rw=(D_f,D_g)/delta(C), D_f=det[C;f], D_g=det[C;g].

Thus full content, primitive height and evaluated primitive value are

    gcd(D_f,D_g)/delta(C),
    (|D_f|+|D_g|)/gcd(D_f,D_g),
    (z*D_f+D_g)/gcd(D_f,D_g).                      (1)

When both determinants vanish there is no nonzero output and no
primitive value. The original price is sum rho_i*|p_i|/delta(C).
Genuine initial polynomial and nonzero failure evaluation are separate
guards: (1) does not prove either.

For n=m+2, project the image of [C;f;g] onto the image of C. The latter
has index delta(C), and the kernel of this projection is precisely
R ker_Z C. Multiplication of indices gives

    |det(RK)|=delta([C;f;g])/delta(C).             (2)

The identical argument for each single output coordinate gives its
coordinate ideal delta([C;f])/delta(C), respectively delta([C;g])/delta(C).
Their gcd is the gcd of all entries of G=RK, hence its first Smith
invariant d1. Set d2=|det G|/d1. Euclidean row and column operations
give integer unimodular P,Q with PGQ=diag(d1,d2), d1|d2. For
x=c*x_prim, gcd(x_prim)=1, let u=Q^(-1)*x_prim. Unimodularity
preserves primitiveness and coordinate gcd, so

    content(Gx)=c*gcd(d1*u_1,d2*u_2)
                 =c*d1*gcd(u_1,d2/d1).             (3)

This includes every dyadic and odd factor. Rank-one images have a
single primitive output direction; rank-zero images have no nonzero
output. Neither is handled by the rank-two formula. Throughout, the
actual original vector is Kx and its price is sum rho_i*|(Kx)_i|.
Smith transformations do not remove or preserve that price automatically.

## Exact required-precision price

Let U,V be the two original-coordinate kernel basis vectors,
e_U=e(U), e_V=e(V), and h=gcd(e_U,e_V)>0. For a requested N put
M=2^max(0,N-v2(h)). One of e_U/h,e_V/h is odd. If the first is odd,

    M*U, t*U+V, t=-(e_V/h)*(e_U/h)^(-1) mod M     (4)

is a full integer basis of the precision sublattice. Interchange U,V
when the second coefficient is odd. At M=1 use the original basis.
If either required guard vanishes identically on this lattice, there
is no admissible vector. Otherwise they exclude two proper lines.

Use the positive definite form sum rho_i^2*w_i^2 to Gauss-reduce (4)
to U',V'. At least one of U',V',U'+V',U'-V' avoids both lines: these
are four distinct directions and each proper line excludes at most one.
Let C0 be the minimum original price of the admissible starters. With
Gram entries a,b,c, any vector sU'+tV' of price at most C0 satisfies

    a*(s+b*t/a)^2+(ac-b^2)*t^2/a <= C0^2,
    |t| <= floor sqrt(C0^2*a/(ac-b^2)).             (5)

The first inequality uses the Euclidean norm bounded by the l1 price.
This gives a finite complete range of t, however large it may be.
For each such t the price in s is convex and piecewise linear, with
breakpoints -t*V'_i/U'_i for U'_i!=0. It tends to infinity as |s|
tends to infinity. A minimum over integers lies at a floor or ceiling
of a breakpoint, or in a constant interval whose endpoints are such
breakpoints. At most two integer s are excluded by the guards, unless
one guard vanishes on the entire line, in which case discard that t.
Testing those floors/ceilings and their two neighbors therefore retains
a least-price admissible integer. Checking every t in (5) proves the
algorithm, with no guessed coefficient cutoff.

The precision lattices are nested, so their minima cannot decrease.
At finite budget B, nonzero evaluation also gives

    2^N <= |e(w)| <= B*max_i |e_i|/rho_i,

where e_i are the original evaluation coefficients. Thus the search in N
has a finite upper bound. For a fixed-value progression h*2^N, replace
the left side by h*2^N. Full content must be recomputed at every retained
vector: doubling an old vector increases raw precision but leaves its
primitive ratio unchanged.

## Application and limits

The retained replay checks full minors and saturated images on 160 actual
banks, (3) on 800 vectors, and complete original-coordinate enumeration
for 18 price minima. It also reconstructs 45 improved budgeted examples.
For example at z=28, exits (2,8,10,13,17), impose zero evaluated shifts
zero and one and the leading constraint. The research page gives an
explicit genuine vector, its full row and its original price. These
calculations are finite exact evidence. They give neither occurrence of
eligible banks on every DIV+H2 orbit nor an unbounded primitive margin.
The algebra also applies to signed and quinary maps; it cannot itself
distinguish the ternary conjecture.
