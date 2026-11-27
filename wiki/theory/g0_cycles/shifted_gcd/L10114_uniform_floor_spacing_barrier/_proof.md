---
name: theory/g0_cycles/shifted_gcd/L10114_uniform_floor_spacing_barrier/_proof
title: "Closed rational controls for full pair spacing and uniform floors \u2014 proof"
desc: "Exact scope and argument for the author-recorded claim."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Closed rational controls for full pair spacing and uniform floors — proof

***

The scope is the uniform-floor relaxation of ordinary closure.

For two distinct rational return phases define the full smooth spacing

    H(i,j)=2^v2(u_i-u_j) * 3^v3(u_i-u_j).

An ordinary nonzero integer difference satisfies `|u_i-u_j|>=H(i,j)`.
This dominates the dyadic CS bound and every two-sided bound obtained by
combining a common future and a common past.

**Proposition (author-proved).** There are positive rational closed return
words with every `u_i>2^512`, and `8u_i-1>68419308663`, satisfying
`|u_i-u_j|>H(i,j)` for every distinct pair. They fail an exponent-dependent
ordinary floor. They are not ordinary cycles and do not refute L2730.

## Parameters, exact closure and height

Take the exact pair (m,T) in the shared evidence asset `parameters.json`, under `giant_closure_parameters`.
The exact interval calculation gives

    2^-600 < Lambda=8m ln 2-T ln(3/2) < 2^-515.

Choose m-1 independent letters in `{11,12}`. Put the final letter
`t_*=T-sum_(i<m-1)t_i`. It exceeds 600 and is distinct from every other
letter for **every** choice of the binary letters. The whole product is
`exp(-Lambda)<1`, so every word has its unique positive rational closing
point, with denominator dividing `2^(T+8m)-3^T`, coprime to six. The giant
letter is unique, so the return word is primitive.

Let `u_0` denote the phase just before the giant letter, and number other
phases backwards from it as `u_p`, `1<=p<m`. Set

    a=3^12/2^20, c=1/[8(1-a)].

Every small-letter slope is at most a<1. At the valley, the cyclic affine
sum includes 1/8 and all its other terms are positive. Thus

    u_0 > 1/(8 Lambda) > 2^512.

Its numerator sum is at most `1/[8(1-a)]`, since the preceding m-1
letters are all small. Since `1-exp(-Lambda)>Lambda/2`, the other exact
endpoint gives `u_0<2^600`. Small returns strictly decrease at these
heights, so `u_0` is the minimum. For `p>q>=0`, inversion of the small
returns and `a<5/8`, `a^2<1/2` give

    u_p-u_q >= (1-a)a^(-p)(u_0-c)
              > (u_0/4)a^(-p)
              > 2^(510+p/2).                         (1)

These inequalities use only exact rational comparisons and the displayed
certified Lambda endpoints. The physical words from L2759 are positive
too: all their U-rows have nonnegative forcing, their non-expanding
divisions have total exponent at most 28 per return, and their starting
high coordinate exceeds the low coordinate. Hence their intermediate
U values exceed `2^(512-28)>1`. L2760 supplies their exact rational
valuation domains and physical closure. Passing to a primitive physical
orbit preserves positivity. No ordinary numerator divisibility is inferred.

## Full pair valuations and a uniform probability bound

Let f be the number of equal future letters of two phases before their
first mismatch, and b the number of equal past letters before their first
mismatch. Subtracting equal rows gives exactly

    v2(u_i-u_j)=sum_(common future)(t+8)+min(t_i',t_j')+5,
    v3(u_i-u_j)=sum_(common past)t+min(t_i'',t_j'').

For the second identity every return phase is a 3-adic unit, congruent to
`1/8 mod 3^11`. At a mismatching predecessor, the smaller power of three
therefore cannot cancel. The first identity similarly uses
`v2(u_i)=t_i+5`. No common segment can contain the unique giant letter,
and a mismatch always has smaller letter at most 12. As `3^12<2^20`,

    H(i,j) < 2^(20(f+b)+37).                         (2)

For a pair `p>q` in the backwards numbering, it suffices that

    f+b <= 23+floor(p/40).

Indeed (2) is then below `2^(497+p/2)`, while (1) is larger by more
than a factor `2^13`.

For two specified positions, equality of a total n letters split into
an a-letter future and an `(n-a)`-letter past has probability at most
`2^-n`. It compares two translated copies of a contiguous length-n
binary string. Overlap creates n independent equality constraints in
chains of the translation step, so it does not increase this probability.
If either string hits the unique giant letter, equality is impossible.
Union over the n+1 splits gives `(n+1)2^-n` for `f+b>=n`.

There are p pairs with larger distance p from the valley. Put
`n=24+floor(p/40)`, and group `40j<=p<=40j+39`. The union probability
of **any** bad pair is less than

    sum_(j>=0) (1600j+780)(j+25) 2^(-24-j)
      = 130160/2^24 = 8135/1048576 < 1/128.

Therefore a choice passing every pair exists. This is a finite, exact
existence argument on a specified closed-word sample space, not an
empirical random search or a claim that a sampled word passed.

## Exact failure of the stronger intended barrier

At the giant phase, ordinary integrality would require at least
`u_0>=2^(t_*+5)`, and the L10106 CRT floor requires the stronger
`u_0>=2^(t_*+5) f(t_*)`, where `f(t_*)>=5`.
But the construction has `u_0<2^600` and `t_*>600`.

Thus it passes both **uniform** consequences of L10106 and all pair
spacings, while failing the actual t-dependent condition. It is a
counterexample to a proposed exclusion from closure, pair spacing and
those uniform floors alone. It is **not** a counterexample to exclusion
using all of the t-dependent floors. The latter implication remains open.

Post-mortem: increasing depth in a pairwise argument, including using both
primes, does not repair this uniform-floor relaxation. The concrete missing
input is phasewise ordinary size at a large-valuation letter, or stronger
closing arithmetic. In particular the “few small phases” observation now
has a closed rational realization at this scope. No barrier to the full exponent-dependent floors is established.
