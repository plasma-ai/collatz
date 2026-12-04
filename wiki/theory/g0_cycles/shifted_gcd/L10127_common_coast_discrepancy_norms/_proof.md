---
name: theory/g0_cycles/shifted_gcd/L10127_common_coast_discrepancy_norms/_proof
title: "Discrepancy valuations and selected-root partitions"
desc: "The exact small-prime part of the word norm and a full-denominator positive-polynomial encoding preserve the closing information but do not justify termwise refinement."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Discrepancy valuations and selected-root partitions

***

Keep a=3^266,b=2^422 and K from the statement. For a binary word of
length m with 0<n<m ones and gcd(m,n)=1, let beta be its reversal,
c_j=sum_(i<j) beta_i, and

    d_j=m*c_j-n*j,   0<=j<m,
    d_min=min d_j, d_max=max d_j, Delta=d_max-d_min,
    F(X)=sum_(j<m)2^(n-c_j)*3^c_j*X^j,
    H(X)=2^n-3^n*X^m.

The
[[theory/g0_cycles/shifted_gcd/L10121_common_coast_word_resultant/_index|whole-word identities]]
give P0=b^(m-1)F(a/b), D=b^m H(a/b)>0 and closed Z_0=K*b*P0/D.
Ordinary closure is exactly D|K*P0. The entire D is prime to six.

## Exact resultant valuations

Since d_j=-n*j mod m, the d_j are distinct modulo m. At every root
theta of H in a two-adic algebraic extension, v2(theta)=n/m. The
valuations of the terms of F(theta) are n-d_j/m. Their minimum is
unique, so v2(F(theta))=n-d_max/m and F(theta) is nonzero. In a
three-adic extension, v3(theta)=-n/m; the term valuations are d_j/m,
again with unique minimum d_min/m.

In the resultant product formula the leading coefficient of H has
absolute value 3^n and appears to exponent m-1. Thus

    v2(Res(F,H))=m*n-d_max,
    v3(Res(F,H))=n*(m-1)+d_min.                     (1)

These equalities retain multiplicities and also prove nonvanishing in
the coprime-count domain. They do not assume a factorization of D.

Let ell=3/2. At the complex roots theta=ell^(-n/m)*zeta,

    F(theta)=2^n sum_j ell^(d_j/m) zeta^j.

Strip exactly the factors in (1). The remaining positive integer is

    R*=2^d_max*3^(-d_min)*abs(product_(zeta^m=1) sum_j ell^(d_j/m) zeta^j).

Fourier orthogonality says the mean of the squared absolute values of
these m sums is sum_j ell^(2*d_j/m). AM-GM therefore bounds their
absolute product by (sum_j ell^(2*d_j/m))^(m/2). Bounding each
summand by ell^(2*d_max/m) yields

    R*<=3^Delta*m^(m/2).                            (2)

The finite evidence checks (1)-(2), stripped-norm rotation invariance
and the selected-root divisor on specified words. It retains the
primitive word 01011010, whose noncoprime counts permit ties and a
zero resultant. The formal factor 3X^2+2 must be cancelled there;
these formulas do not bypass that separate exception.

The norm-size obstruction also remains exact. For A^500 B^1001,
Delta=500500 and the stripped norm is

    (3^500500-2^500500)/((3^500-2^500)(3^1001-2^1001)).

It has 790895 bits, while D=2^634423-3^400267 has 634423 bits.
Nevertheless gcd(D,R*)=1. Removing all powers of two and three does
not rescue a uniform comparison K*R*<D. The intersection with D,
or the actual selected root, is essential.

## A full-denominator selected-root coordinate

Work modulo the full D. The units x=a/b and y=3/2 satisfy x^m*y^n=1.
Choose m*U+n*V=1 and define t=y^U*x^(-V). Then

    t^m=y,  t^(-n)=x,
    t^(266m+n)=2^156,  t^(422m+n)=3^156 mod D.

The first two equations follow by the Bezout identity and x^m=y^(-n).
The third follows from y^266*x^(-1)=2^156, and multiplying it by
(t^m)^156 gives the fourth. Thus the original constants are retained.

Define the positive coefficient polynomial

    h_w(T)=sum_(j<m) T^(d_j-d_min).

Its exponents are distinct. Direct evaluation gives
F(x)=2^n*t^d_min*h_w(t) mod D, so all removed factors are units.
Consequently

    gcd(D,P0)=gcd(D,h_w(t)),
    gcd(D,K*P0)=gcd(D,K*h_w(t)).                     (3)

These are complete gcd equalities, including every prime power.
The construction does not substitute some other root detected by a norm.

## The first partition is exact; the next is false

Write H_b for the sum of t^(d_j-d_min) over positions with beta_j=b.
Since d_(j+1)-d_j=m*beta_j-n and d_m=d_0, the weighted cyclic
increments telescope. This gives

    (x-1)(H_0+H_1)+x*(y-1)*H_1=0 mod D.

Here x*(y-1)=x/2 is a unit. Any divisor of D and H_0+H_1 therefore
divides both H_1 and H_0; the converse is immediate. Hence

    gcd(D,P0)=gcd(D,H_0,H_1).                       (4)

This is a gcd-preserving split, not new divisor information. In
particular it cannot simply be iterated over longer contexts.

For the actual positive closed word 00011, m=5,n=2, raw gcd 7 and
t=3 mod7. Its discrepancies are (0,3,6,4,2). Both one-letter sums
vanish, but the weighted current/next pair sums are

    pair          00   01   10   11
    value mod7     5    2    6    1.

The unique 11 occurrence contributes the unit 1. The prime-power
control 0^21 11 has raw gcd 49 and t=38 mod49, both one-letter
sums zero, but pair sums (26,23,48,1). These are full closing-root
computations with the actual a,b,K, not freely chosen modular roots.

The remaining algebraic degree of freedom explains the failure. Modulo
a common divisor g, let P_ab be the weighted pair table. Its row sums
vanish. Shifting a weight multiplies it by x*y^a, so the column
relations are P_0b+y*P_1b=0. They permit

    (P_00 P_01) = ( y*T  -y*T ),
    (P_10 P_11)   (  -T     T  ),

for nonzero T. An unweighted zero-column assertion would be false.
The complete boundary polynomial of L10121 still vanishes as a
consequence of F(x)=0; its individual transition terms need not.

## Scope and verification

The evidence tests (3)-(4) modulo the complete D for 00011,0011011
and 0^21 11, retaining multiplicity 49, and checks the displayed
pair failures. The unbounded seven-adic family, finite-prime controls,
wrong-root norm example, and primitive formal-factor exception retain
their scopes. None is asserted to be an ordinary countercycle.

All deductions here are author-recorded, tier 0, and use no Rhin
estimate. The exact encoding leaves open the word-dependent prime
power that would separate K*P0 from D. The higher-context correlation
T is not controlled by its one-letter marginals. Neither this missing
control nor the general shifted-gcd bound is resolved by (1)-(4).
