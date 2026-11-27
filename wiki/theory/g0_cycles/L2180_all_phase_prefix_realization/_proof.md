---
name: theory/g0_cycles/L2180_all_phase_prefix_realization/_proof
desc: >-
  Complete author-recorded proof, with exact hypotheses, controls and limitations.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2180_all_phase_prefix_realization/_proof

***

## Ordinary integer coordinates

Set Q=2^delta and write e_i=1+delta k_i, k_i>=0. For an odd
numerator n_i=-d modulo the odd number M, put

    n_i+d=2M u_i,
    t_i=(Q^(k_i)-1)/M,
    2^(e_i) u_(i+1)=3u_i+d t_i.

Here t_i=0 if k_i=0. The last row is equivalent to
3n_i+d=2^(e_i)n_(i+1). Conversely the all-phase congruence in a
closed rational cycle, together with gcd(d,M)=1, gives
2^(e_i)=2 modulo M. The order of 2 modulo 2^delta-1 is exactly
delta: for 0<j<delta, 0<2^j-1<M. Hence every e_i=1 modulo delta.
This congruence also propagates from one numerator along any
prescribed admissible word.

## Every finite prefix

Compose a prescribed length-L word to obtain

    2^E u_L=3^L u_0+d C

with integer C and E=sum e_i. Since 3 is invertible modulo 2^E,
choose u_0 in the unique residue making the right side divisible
by 2^E. Reducing first modulo 2^(e_0), cancelling the odd factor
3^(L-1), dividing the first row and repeating shows that every
prefix u_i is an integer, not just u_L.

CRT permits u_0=1 modulo d as well. Adding a sufficiently large
multiple of 2^E d makes all u_i positive and all n_i=2M u_i-d
greater than d; each is odd. Initially gcd(n_0,d)=1 because
gcd(2M,d)=1. The exact numerator rows preserve this gcd since
both 2 and 3 are units modulo d. Thus every phase has reduced
denominator exactly d. Its next numerator is odd, so the row's
prescribed e_i is its exact dyadic valuation.

The construction uses ordinary finite integers. It is not merely
a 2-adic lift, a collection of independent edges or a density
assertion. Closing the word would additionally require

    (2^E-3^L)u_0=d C,

an exact equality not imposed by the prefix CRT.

## A necessary global divisibility

Here common reduced odd form means d and every n_i are odd, with
gcd(n_i,d)=1. The row equation would force 3 to divide n_(i+1)
if 3 divided d, so d is also coprime to three. Define G,H as in the
statement. The equality

    3(n_i+d)=2^(e_i)(n_(i+1)+d)-d(2^(e_i)-2)

shows that G divides d(2^(e_i)-2) for every i. Since gcd(G,d)=1,
cancel d and take the gcd. The elementary Euclidean identity
gcd(2^a-1,2^b-1)=2^gcd(a,b)-1 gives G|2(2^H-1), including zero
exponents e_i-1 in the gcd. If H were zero, every e_i would be
one, whose affine fixed point is negative. Thus H>0. Oddness of
n_i,d makes G even.

## Exact obstruction and its limits

A proposed fixture with 1<d<=strip23(M), gcd(d,6M)=1 and all
residues n_i=-d modulo M would have G>=2M>2d. Here strip23
removes all factors two and three. A uniform G<=2d theorem for
positive rational cycles of minimum greater than one would obstruct
such a fixture, but that inequality is unproved here. The prefix
theorem shows that a forbidden finite permitted word cannot prove
it. A cycle argument must use closed return or additional global
structure.

The exact path at delta=3,d=5,

    u: 169,32,48,72,108,162,243,
    e: 4,1,1,1,1,1,

has reduced numerators (2361,443,667,1003,1507,2263,3397).
Every displayed phase is -5 modulo seven and greater than five.
Its odd-to-odd return expands; the next exponent is two, so it
exits the admissible class and is not a cycle. Thus an elementary
single-return contraction is false even in the small-denominator
domain.

The cycle (211,323,491,743,1121)/13 with word (1,1,1,1,4) has all
residues -13 modulo seven and minimum greater than one. It fails
the bound d<=7, and is not the proposed fixture. These two controls
distinguish finite-prefix freedom, periodicity and the denominator
hypothesis.
