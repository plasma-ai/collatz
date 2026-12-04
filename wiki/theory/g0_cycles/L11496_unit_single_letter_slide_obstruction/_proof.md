---
name: theory/g0_cycles/L11496_unit_single_letter_slide_obstruction/_proof
title: "Single-letter slides cannot preserve a nonterminal unit cycle \u2014 argument"
desc: "Author-recorded argument, precise premises, and exact computational reduction."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Single-letter slides cannot preserve a nonterminal unit cycle — argument

***

## Native carry and the lattice condition

For a binary word `W` with length `N`, odd count `K`, and odd positions
`s_0<...<s_(K-1)` starting at zero, define

    C(W)=sum_j 3^(K-1-j)*2^(s_j),  D=2^N-3^K.

Its formal affine map is `(3^K*t+C(W))/2^N`. For the actual unit source,
`C(U)=D*x_0`, `D>0`, and `K<N<2K`. The last strict inequality follows
from `2^N=product_odd(3+1/x)<4^K`; a nonterminal cycle has no row 1.
In particular `gcd(D,6)=1`.

Moving one odd letter through `r` even letters changes `C`, up to sign
and a 2,3-unit, by `2^r-1`. Moving one even letter through `r` odd letters
changes it by `3^r-2^r`. The unchanged surrounding word contributes only
the 2,3-unit. Thus the respective necessary and sufficient lattice
conditions are `D | 2^r-1` and `D | 3^r-2^r`.

## Published input

[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's Proposition,
display (7), page 160]] supplies, for integers `u_0,u_1,u_2` and
`H=max(|u_1|,|u_2|)>=2`,

    |u_0+u_1 log 2+u_2 log 3| >= H^(-13.3).

The publication is *Approximants de Padé et mesures effectives
d'irrationalité*, Progress in Mathematics 71 (1987), pp. 155–164.
The primary transcription and printed proposition page have been checked.
Its published proof is imported, not independently verified here. The
asymptotic exponent 7.616 is not used.

## One odd letter through evens

For `1<=K<N<=2K`, `D>0`, except `(N,K)=(2,1)`, we prove

    D > 2^(N-K)-1.                                      (G)

If this failed, `z=D/2^N<2^-K`, and
`0<Lambda=N log 2-K log 3=-log(1-z)<2^(1-K)`.
Rhin with `(u_0,u_1,u_2)=(0,N,-K)` gives
`Lambda>=N^-13.3>(2K)^-14`. Hence `2^(K-1)<(2K)^14`.
This fails at `K=128` because `2^127>256^14`; its left-to-right ratio
increases thereafter because `129^14<2*128^14`.
The exact scan `1<=K<=127`, `K<N<=2K` covers 8128 pairs, 3436 with positive
`D`, and leaves only `(2,1,1)` as `(N,K,D)`. This is `block_slide_gap.py`.
For a nonterminal cycle, `r<=N-K`, so (G) forbids the divisibility.

## One even letter through odds

Put `A=3^r-2^r`, `1<=r<=K`. If `D | A`, the identity

    D=2^r*B-3^(K-r)*A,  B=2^(N-r)-3^(K-r)

implies `B>0` and `D | B`. Therefore

    D^2 <= A*B < 3^r*2^(N-r) <= 3^K*2^(N-K) < 2^(2N-K).

For `K>=2`, this gives `Lambda<2^(1-K/2)`, and Rhin implies
`2^(K/2-1)<(2K)^14`. It fails for `K>=256`: at 256 use
`2^127>512^14`, and thereafter use `257^28<2*256^28` for monotonicity.
The exact scan over `K<256`, `K<N<=2K`, `1<=r<=K` checks 13674 positive
determinant types and 2323841 possible slides. It leaves only

    (N,K,r,D)=(2,1,1,1), (5,3,2,5), (8,5,4,13).

All 10 words of type `(5,3)` and 56 of type `(8,5)` have nonzero carry
residue modulo their determinant; the residue sets are respectively
`{1,2,3,4}` and `{1,...,12}`. Neither can be an ordinary unit cycle.
The remaining type is terminal. `dual_slide_probe.py` recomputes the finite
scan and all 66 words.

These two reductions also exclude a single adjacent exchange. Directly,
that exchange changes the carry by a 2,3-unit, so would require `D=1`;
modulo 8 and the small cases give only `(N,K)=(2,1)`.

## Controls

At offset `q`, the residual condition is `D/gcd(D,q) | Delta C`.
For `q=5`, source 19 has residual determinant 1, and an odd-letter slide
produces `(23,37,58,29,46)` with maximum 58 below 76.
For `3x-1`, the cycles through 5 and 17 have determinants -1 and -139,
so the positive-determinant premise fails. For `5x+1`, type `(7,3)` has
`2^7-5^3=3<=2^4-1`, contradicting the multiplier-five version of (G).
Sliding an odd letter through two evens takes its cycle through 13, maximum
208, to its cycle through 17, maximum 108. These are explicit differences
in the arithmetic, not a density or offset-normalization inference.


## Verification record

Author-recorded. The accompanying exact evidence checks the stated finite
obligations; the mathematical reduction and any published input have not
received independent review here.
