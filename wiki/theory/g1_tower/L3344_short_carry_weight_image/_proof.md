---
name: theory/g1_tower/L3344_short_carry_weight_image/_proof
desc: |
  Counting integer coefficient arrays, then removing two common specialization factors, bounds one nonzero affine image while retaining the exact-root alternative.
tags: []
sources: []
created: 2026-10-26T21:30:00Z
updated: 2026-10-26T21:30:00Z
---

# theory/g1_tower/L3344_short_carry_weight_image/_proof

***

The norm of a polynomial in one or two variables is the sum of the
absolute values of all its coefficients. Put f_x=eta sum x^j q^(s_j)
as in the statement. Repeated s_j are allowed: they represent several
even steps at the same odd ordinal, so this representation retains
general gaps rather than replacing their carry coefficients by ones.

## The finite coefficient construction

Write A(x,q)=sum a_(i,l) q^i x^l with 0<=i<=n and 0<=l<=D.
Impose [A f_x]_q^k=0 for n<k<N. There are at most

    m=(N-n-1)(D+J+1)

scalar equations in v=(n+1)(D+1) unknowns. After multiplying by eta,
each equation is a sum of at most J+1 distinct unknowns, with coefficient
one. Distinctness uses the distinct exponents j of x, even when some
s_j coincide.

The (B+1)^v coefficient arrays in {0,...,B}^v have at most
((J+1)B+1)^m images. Since B>=1,

    ((J+1)B+1)^m <= (J+2)^m B^m
                         <= B^v < (B+1)^v.

Two arrays collide. Their nonzero difference A has every coefficient
of absolute value at most B and ||A||_1<=vB. Let C be the truncation
of A f_x through q-degree n. Then

    A f_x-C=0 mod q^N,       deg_q C<=n.                 (1)

This constructs a nonzero universal relation; it does not yet assert
that its specialization is nonzero or that its affine value is nonzero.

## Two integral deflations cost no coefficient norm

If A(2,q)=0, divide A by its full factor (x-2)^t. The quotient
A_1 lies in Z[x,q]. Equation (1) implies that C has the same factor;
division preserves (1) because x-2 is nonzero in the coefficient domain.
Equivalently C_1 is the truncation of A_1 f_x. The reverse triangle
inequality gives, for every polynomial U,

    ||(x-2)U||_1 >= 2||U||_1-||xU||_1 = ||U||_1.

Thus ||A_1||_1<=vB, its x-degree is at most D, and A_1(2,q) is
nonzero. Put P_1=A_1(2,q), C_2=C_1(2,q). Since
||f_2||_1=sum_(j=0..J)2^j=2^(J+1)-1, even with repeated s_j,

    ||P_1||_1+||C_2||_1 <= vB 2^D (1+||f_2||_1)
                             = vB 2^(D+J+1).            (2)

If both P_1 and C_2 vanish at q0=2/a, their common primitive
factor 2-aq divides both in Z[q], by the rational-root theorem and
Gauss's lemma. Divide by the largest common power. This preserves
the order N in (1): 2-aq has nonzero constant coefficient and hence
order zero in the ring of formal power series over Q. The quotient
polynomials are integral.
Moreover

    ||(2-aq)U||_1 >= (a-2)||U||_1 >= ||U||_1.

The resulting pair (P,B_0) still satisfies (2), has degree at most n,
and has a nonzero evaluation vector at q0. Its P-part is nonzero.
This deflation does not remove the different possibility
kappa M P(q0)+B_0(q0)=0 at an integer M.

## Full clearing and complete content

Let d=max(deg P,deg B_0)<=n and set

    F(X)=a^d(kappa X P(2/a)+B_0(2/a)).                  (3)

This is a nonzero integer polynomial of degree at most one. Evaluation
and (2) give ||F||_1<=kappa a^n vB 2^(D+J+1)=W.
If kappa M+f_2(2/a)=0 modulo 2^N, (1) gives 2^N|F(M):
the integer coefficients in its remainder have q-degree at least N,
and v2(2/a)=1. For M>=1 and F(M)!=0,

    2^N <= |F(M)| <= M||F||_1 <= MW.                   (4)

Let g=2^t g_odd be the full coefficient gcd of F. Then F/g is
primitive, its nonzero value has valuation at least N-t, and
||F/g||_1<=W/g. Consequently its valuation-minus-height is at least
N-log2 W+log2 g_odd, so (4) survives complete primitivization.
Neither selected prime divisors nor the content of an endpoint is used.

## An explicit sparse parameter range

For n>=8 take N=floor(7n/4), D=8(J+1), and B=(J+2)^6.
With r=N-n-1<=3n/4, one has

    v=(n+1)(8J+9),       m=r(9J+9),
    6v>7m.

Thus v>m and 6(v-m)>=m, which proves the required power inequality.
The logarithm of the bound in (4) is

    N-n log2 a-log2 kappa-9(J+1)
       -log2((n+1)(8J+9))-6 log2(J+2).                  (5)

For fixed kappa, a=3 and J=o(n), it equals
(7/4-log2 3)n-o(n), which tends to infinity. The 3-specific
inequality is 3^4<2^7. At a=5 this leading coefficient is negative.
For an actual word J+1 is the number of individual even steps before
odd ordinal N; J=o(n) is a sparsity assumption. H1 does not, by itself,
give this condition, because shallow intermediate runs can persist.

## The exact root cannot be omitted

For the positive 3x+1 cycle at seed 1, the universal source is
q/(1-xq), with pair (1-xq,q). At x=2 and q0=2/3, the original
bank chart has kappa=2 and M=1. Its primitive affine image is 1-M,
so it vanishes at the actual bank although the pair image is nonzero.

For the positive 3x-1 cycle at seed 5, use source
-q^2/(1-xq^2) and pair (1-xq^2,-q^2). At q0=2/3, kappa=4
and M=1, the primitive form is M-1. For the positive 5x+1 cycle at
seed 1, use source (1+x+x^2)q^2/(1-x^3 q^2) and the corresponding
denominator-numerator pair. At q0=2/5, kappa=4 and M=1, its
primitive image is 1-M. The chart 4M=1 modulo three is satisfied.
These are actual positive integer controls. Their even-step densities
are nonzero, so they do not refute the sparse asymptotic alternative;
they refute dropping its exact-root alternative merely because the
polynomial image is nonzero.
