---
name: theory/models_computation/weak_proper_interpretations/L8310_compact_normalized_prefix_obstruction/_proof
desc: "Zero fair exponent prevents contracting words; a compact minimal-rank image gives a persistent prefix and a finite climb contradiction."
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:20:00Z
---

# theory/models_computation/weak_proper_interpretations/L8310_compact_normalized_prefix_obstruction/_proof

Use a fixed Euclidean operator norm, and include the empty word among
products. Let S be the closure of all D-word products. By hypothesis S
is a compact matrix semigroup containing the identity.

## Zero fair exponent forces constant spectral radius

The norm ||x||_* = sup_(A in S)||Ax|| is finite and equivalent to the
Euclidean norm. Every member of S is nonexpansive in this norm. Suppose
a finite word product B has spectral radius less than one. Some power
B^j has operator norm at most theta<1 in this norm. In an independent
uniform digit block of length ell=j|w|, this word occurs with probability
p=2^(-ell). Every other block is nonexpansive. For k independent such
blocks, submultiplicativity gives

    E log||D_(k ell)||_* <= kp log(theta).

Thus the limiting fair exponent is strictly negative, a contradiction.
A zero product is also covered, using any positive theta<1 as an
upper bound for its norm. Equivalence of norms changes each logarithm
by a bounded constant and does not change the exponent. Therefore
every finite word product has spectral radius one. Continuity of
spectral radius gives the same conclusion for every member of S.
In particular zero is absent from S.

## A persistent prefix exists even with singular matrices

Choose B in S of the smallest rank k>=1, and put E=im B. For every
A in S, AB is in S and has rank k. Hence A is injective on E.
Compactness of S and of the unit sphere of E gives a uniform number
eta>0 such that

    ||Av||>=eta ||v||,  A in S, v in E.

The span of the orbit of the nonzero vector y=pi s under the
irreducible pair D0,D1 is the whole quotient space. Thus some finite
word v has BD_v y nonzero. Put u=BD_v y. Approximate B by finite
word products D_t. Since S is uniformly bounded, t can be chosen
so that, simultaneously for every A in S,

    ||A(D_t D_v y-u)|| < eta ||u||/2.

Consequently one fixed word w, whose product is D_t D_v, satisfies

    ||D_q D_w y|| >= eta ||u||/2 >0

for every finite suffix q. This uses no assumption that all matrices
are invertible, that S is a group, or that the actual seed initially
lies in a minimal-rank image.

Let h0 be the positive integer with binary expansion 1w, and let
d=|w|. All integers in

    [h0*2^j, (h0+1)*2^j)

have this prefix followed by j digits. The intertwining relation
therefore gives a constant a0>0, independent of j and the suffix,
with

    ||pi X(n)||>=a0 r^(d+j),
    q(X(n))>=c a0^2 r^(2(d+j))-C0.

The readout lower bound is an explicit hypothesis. It is not replaced
by irreducibility or ordinary observability.

## Actual integer endpoints give the contradiction

For each sufficiently large K set j=2K. The displayed interval has
width 4^K>3^K and therefore contains an integer y_K congruent to -1
modulo 3^K. Set

    m_K=(y_K+1)/3^K,
    x_K=2^K m_K-1.

These are positive integers, and m_K tends to infinity. Exactly K
successive shortcut odd steps give

    x_K -> ... -> y_K=3^K m_K-1.

Every start is at least three. Their length difference satisfies

    L(y_K)-L(x_K)=K log_2(3/2)+O(1),
    L(x_K)=O(K).

For example (y_K+1)/(x_K+1)=(3/2)^K, and changing either
logarithm from n+1 to n and then flooring costs a bounded amount.

The full-source product bound and the fixed seed give

    q(X(x_K))<=C1 r^(2 L(x_K))(L(x_K)+1)^(2h).

The target lies in the persistent prefix cylinder, so its readout is
at least C2 r^(2 L(y_K))-C0, with C2>0. The ratio of this exponential
scale to the source upper bound tends to infinity: r>1, the length
gain is a positive multiple of K, and the remaining factor is only
polynomial in K. For large K, W(y_K)>W(x_K), contradicting the
weak comparisons along the finite climb.

## What this does not infer

An all-word product bound is not a bound on only odd word lengths.
The fair exponent assumption is not an ordinary spectral radius
calculation on the two generators. For a PSD readout, removing its
largest common invariant kernel does not prove the readout lower
bound on actual numeral states. These inputs remain separate.

The construction uses one actual positive integer for each finite
comparison segment. Choosing new m_K as K changes does not construct
a divergent trajectory. Bounded cycles of the signed controls remain
compatible with weak constant values. A parallel argument for another
map would need its own literal finite-climb identity; no assertion of
5x+1 divergence is used here.
