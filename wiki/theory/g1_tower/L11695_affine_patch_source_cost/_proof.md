---
name: theory/g1_tower/L11695_affine_patch_source_cost/_proof
desc: |
  Exact Gaussian cancellation, ternary denominator endpoints, and a
  primitive pullback show that one affine patch cannot pay its prefix.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T05:27:47Z
---

# theory/g1_tower/L11695_affine_patch_source_cost/_proof

Use the notation of the statement and let alpha=log2 3. At a=s^2 the
depths through a+2s are d_a+j=e+j. The restriction L<=2s retains the
terminal depth within that affine patch. A unit-gap row is

    3^d_i u_i+1=2^(d_(i+1)+1)u_(i+1).

All source forms below use the same u_0 as the complete prefix.

## Finite cancellation and all denominators

Write f_k=q^(k(k-1)/2). The Gaussian finite-product identity gives,
for k>=n,

    [Z^k](Q F)=q^(k(k-1)/2)
                 product_(t=m+1)^(m+n)(1-q^(t-k)),
    F(Z)=sum_(k>=0) f_k Z^k.                        (1)

Indeed, divide the convolution by f_k and expand
product_(j=0)^(n-1)(1-q^(m+1-k+j)) using the elementary Gaussian
recursion. Thus the coefficients m+1 through m+n vanish. At
L=m+n+1 the valuation of the first residual term, including z^L, is

    E=m(m+1)/2+mn+(e+2)L.                           (2)

The minimum valuation in this term is unique. For k>=L the valuation
increases by k-n+e+2 on passing from k to k+1. Thus (2) is exact
for any longer truncation which contains that term.

The Gaussian polynomial [n choose j]_q has degree j(n-j), leading
coefficient 1, and integer coefficients. In the k-th coefficient of P
the largest possible exponent in the ternary denominator, from index j,
is

    k(k-1)/2+j(m+n-k)-j(j-1)/2+(e+1)k,
    0<=k<=m, 0<=j<=min(n,k).

It strictly increases with j through the allowed range; after taking
the largest j it strictly increases with k. Its unique maximum is at
(k,j)=(m,n), and equals H. Hence 3^H P(z) is an integer not divisible
by 3. The corresponding maximum for Q(z) is
mn+(e+1)n, uniquely at j=n. Therefore

    v3(3^(H+e)Q(z))
      =(m-n)(m-n-1)/2+(e+1)(m-n)+e > 0.             (3)

The integer pair (3^(H+e)Q(z),3^H P(z)) is odd: its constant terms
are odd and every nonconstant specialized monomial is even. Its full
content is consequently odd and prime to 3. After primitive division,
gcd(A_l,B_l)=1, A_l is odd and divisible by 3, and B_l is prime to 3.
In particular A_l is a nonzero integer.

## Both residuals in the exact native identity

For the local affine prefix of length L, its complete source sum is

    3^e C_local/3^P_local
       =F_L(z):=sum_(i=0)^(L-1) f_i z^i.

Although F_L stops before the first uncancelled coefficient of QF,
the polynomial QF_L-P has leading error (2). To see this directly,
its degree-L coefficient differs from (1) by -f_L. The latter has
strictly larger valuation, because n>=1; omitted later coefficients
have still larger valuation. The same leading error therefore remains.
The endpoint clock satisfies

    K_local=L(e+2)+L(L-1)/2,
    K_local-E=n(n+1)/2>0.

Before primitive division the evaluated source form obeys

    (3^(H+e)Q(z))u_a+3^H P(z)
      =3^H[Q(z)3^(e-P_local)2^K_local u_(a+L)
              -(Q(z)F_L(z)-P(z))].                 (4)

Q(z) is a dyadic unit. The endpoint term has valuation K_local and
the carry residual has valuation E. Since they differ, the value in
(4) is nonzero and has exact valuation E. Dividing by the odd content
preserves that valuation. This conclusion does not require identifying
a real infinite series with its 2-adic value.

## Primitive pullback to the original source

Substituting 2^K_a u_a=3^P_a u_0+C_a gives

    A'u_0+B'=2^K_a(A_l u_a+B_l),
    A'=3^P_a A_l,       B'=A_l C_a+2^K_a B_l.       (5)

A' is odd. A common prime p other than 2 or 3 would divide both
A_l and B_l, contrary to local primitivity. Equation (3) and 3 not
dividing B_l show that 3 does not divide B'. Thus gcd(A',B')=1:
the entire incoming carry in (5) supplies no additional content refund.
By (4) and (5) the valuation is K_a+E, while the full coefficient
height is at least |A'|>=3^P_a. Its margin is therefore at most
E-Gamma_a.

For the nonlinear grammar, direct summation gives

    K_a=P_a+2a+floor(sqrt(a)),
    P_(s^2)=s^4/2+O(s^3),
    Gamma_(s^2)=(alpha-1)s^4/2+O(s^3).

Uniformly for m+n+1<=2s, formula (2) is O(s^3), since e=d+s^2+s.
The upper margin tends to minus infinity because alpha>1. Even
granting free local coefficient height cannot offset this incoming
phase. The conclusion concerns (5), not arbitrary combinations of
local forms.

This algebraic obstruction also makes sense for other odd multipliers;
it is a limitation of a construction, not an orbit exclusion. The
positive ternary exclusion in the exactly affine calibration instead
uses 2^21>3^13, whose analogue with 5 is false. Control cycles remain
outside the increasing-depth hypothesis.
