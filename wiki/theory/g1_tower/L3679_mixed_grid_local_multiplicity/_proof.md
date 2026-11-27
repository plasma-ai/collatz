---
name: theory/g1_tower/L3679_mixed_grid_local_multiplicity/_proof
desc: A quadratic coefficient transform preserves a weighted local norm and bounds
  the full multiplicity of two geometric source strings. Proof and exact scope.
tags: []
sources: []
created: '2026-10-27T21:40:00Z'
updated: '2026-10-27T21:40:00Z'
---

# theory/g1_tower/L3679_mixed_grid_local_multiplicity/_proof

***

For units q,z0,z1 and integers h>=1,m>=0, define

    H(v)=prod_(s=0,1;k=m+1..m+h)(v-q^k/z_s),
    T_q(v^i)=q^(i(i+1)/2)x^i,  P=T_q H.

All valuations below use v(p)=1. A finite unramified extension to
include the indicated roots of unity does not change an ideal's
valuation. The ideal includes all evaluations P(q^j), j>=0.

## Local lemma

Let R be the valuation ring of an unramified extension of Q_p, p odd,
with valuation v(p)=1. Let q,z0,z1 be units, q not a root of unity.
Let L be the order of q in the residue field and put

    t0=v(q^L-1)>0,   epsilon=(-1)^(L+1),
    s_s=v(z_s^L-epsilon),   w=t0/2.

An infinite value s_s is allowed. Set
J=(P(q^j):j>=0), and v(J)=min_j v(P(q^j)). Then either L>2h and
v(J)=0, or

    v(J) <= 2 ceil(h/L) [min(t0/2,s_0)+min(t0/2,s_1)]
            +v((2h)!).                                  (LM)

The number 2 in (LM) is from the transform and interpolation, not
from assuming that the two source contributions cannot cancel.

### 1. Weighted Gauss norm and its last minimum

After a finite unramified extension, write q=omega u, where omega is
the Teichmuller root of unity of exact order L and u=1+b, v(b)=t0.
Take mu a root of unity with mu^L=epsilon. Both root sets

    A={alpha: alpha^L=epsilon}, B={beta: beta^L=1}

are present in a further unramified extension. These extensions do
not change valuations or the minimum valuation of a fixed ideal.

For F(x)=sum_i c_(alpha,i)(x-alpha)^i define

    s_A(F)=min_(alpha in A,i) [v(c_(alpha,i))+i w],
    b_A(F)=max{i: some alpha attains that minimum at i}.

These are finite for a nonzero polynomial. Analogous definitions
apply to B. The second quantity is the last degree attaining the
weighted norm; it is needed to control interpolation without paying
the entire polynomial degree.

### 2. The near-identity quadratic transform is an isometry

For any unit beta, the coefficient of (x-beta)^j in
T_u((x-beta)^i), i>=j, is

    binom(i,j) beta^(i-j) Delta^(i-j)
          [u^(k(k+1)/2)] at k=j.

Expand u=1+b. In the coefficient of b^r, the expression
binom(k(k+1)/2,r) is a rational polynomial in k of degree at most
2r, taking integral values at nonnegative integer k. Its difference
of order i-j vanishes if 2r<i-j. Hence the displayed coefficient
has valuation at least ceil((i-j)/2)t0 >= (i-j)w. There are no
coefficients with j>i; the diagonal coefficients are units.

The same assertion holds for T_u^-1: replace k(k+1)/2 by its
negative and use the integral binomial expansion of (1+b)^(-N).
Thus T_u and its inverse preserve the weighted norm at every beta,
and hence their minimum over B. They also preserve the last degree
attaining it: at the last such degree the diagonal unit cannot be
cancelled by any higher degree, whose weighted valuation is strictly
larger. All degrees above it remain strictly larger.

This is an exact finite-difference argument. It uses no p-adic
logarithm or factorial-denominator estimate for an exponential.

### 3. The root-of-unity transform is also an isometry

Write c_i=omega^(i(i+1)/2). Since c_(i+L)=epsilon c_i, the sequence
c_i/mu^i is L-periodic. Discrete Fourier inversion expresses T_omega
as an R-linear combination of substitutions

    F(x) -> F(mu omega^r x),  0<=r<L.

The inverse has the same form between the two center sets. Fourier
inversion uses only 1/L, which is a unit. For each Taylor degree j
separately, these substitutions give an invertible integral matrix
between the vectors of Taylor coefficients at A and at B. Its
inverse is integral as well. They preserve the minimum valuation at
each degree. Consequently T_omega preserves both the weighted norm
and its last minimum, from A to B.

Because T_q=T_u T_omega, writing (s,b*)=(s_A(H),b_A(H)) gives

    s_B(P)=s,   b_B(P)=b*.                              (W)

### 4. The two geometric root strings bound the local weight

At a fixed alpha in A, Gauss norm multiplicativity for a product of
linear factors gives

    s_alpha(H)=sum_roots rho min(w,v(alpha-rho)),
    b_alpha(H)=#{rho: v(alpha-rho)>=w}.

For one source string, at most ceil(h/L) roots reduce to alpha: the
residues q^k/z_s cycle with exact period L. Every other root has
distance valuation zero. For a root in the matching residue class,
L is a unit and

    v(alpha-q^k/z_s)=v(epsilon z_s^L-q^(kL)).

As q^(kL)=1 modulo valuation t0, truncating at w=t0/2 gives exactly
min(w,s_s). In particular

    s <= ceil(h/L)[min(w,s_0)+min(w,s_1)],
    b* <= 2 ceil(h/L),   s >= b* w.                    (R)

For the last inequality, select a center attaining s and b*: its
b* near roots each contribute w, and all other contributions are
nonnegative. The possible equality case v(alpha-rho)=w is counted
in b*, as the last, rather than the first, minimum requires.

### 5. Interpolation only pays the last minimum

Choose beta=omega^r where the coefficient c_(beta,b*) in P has
valuation s-b*w. Interpolate with the b*+1 nodes

    x_j=q^(r+Lj), j=0,...,b*.

They all have v(x_j-beta)>=t0. As R is unramified and p is odd,
ordinary lifting the exponent gives

    v(x_j-x_i)=t0+v_p(j-i).

The divided difference of order b* of P at these nodes has valuation
exactly s-b*w. Its degree-b* Taylor term is c_(beta,b*); every
higher Taylor term contributes a complete homogeneous polynomial
of degree i-b* in x_j-beta, with valuation at least (i-b*)t0.
By (W) its weighted coefficient is strictly larger than s, so
none can cancel the degree-b* term. Lower degrees vanish.

On the other hand the Lagrange formula expresses that divided
difference using values in J, with denominator valuations

    b* t0+v_p(j!(b*-j)!) <= b* t0+v_p(b*! ).

Therefore

    v(J) <= s+b*(t0-w)+v_p(b*!)
          <= 2s+v_p((2h)!).

Here b*<=2h, and s>=b*w from (R). This proves (LM). If L>2h,
reduction of P, which has a unit leading coefficient, cannot vanish
at all L distinct residue nodes; hence v(J)=0 directly.
