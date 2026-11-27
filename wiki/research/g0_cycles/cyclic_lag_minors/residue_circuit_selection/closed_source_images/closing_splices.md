---
name: research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/closing_splices
desc: "An explicit rational obstruction to the geometric core cover and its charged closing-splice repair."
tags: []
sources: []
created: 2026-10-29T04:23:05Z
updated: 2026-10-29T04:23:05Z
---

# research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/closing_splices

***

Set F0=43289/1909 and Fbar=45198/1909, and use the cores and real envelope of
[[theory/g0_cycles/L2995_paid_prefix_core_cover/_index|L2995]]. Here H denotes
the numerical inequality m<(2^18433/3)K^(17/3); its truth on a rational
family does not make that family ordinary.

The claim that these geometric and real-floor data alone force a
successful parsing is false, even with minimum above 2^71 and the numerical
H condition. This is **not** a refutation of an ordinary-source theorem.

Take the mechanical base exponents

    a_i=floor(A(i+1)/K)-floor(Ai/K),
    A=325919355854421968365,
    K=205632218873398596256.

The same certified logarithm brackets give 0<g_-<g=A-K log2(3)<g_+<1.
For every rotation its unit rational labels lie strictly between
K/(6g_+) and 2K/g_-. Here A/K is between 3/2 and 2, so its exponents are
1 or 2 and its ones are isolated. Its final exponent is two.

The bounds on all base rotations follow directly from their mechanical
prefixes. For a rotated prefix, -1<B_i-A*i/K<1, so its normalized numerator
summands lie strictly between lambda/6 and 2/3, where lambda=2^(-g).
Thus K*lambda/6<S/2^A<2K/3. The elementary inequalities
2^g-1<g and 1-2^(-g)>g/2 for 0<g<1 give the stated fixed-point bounds.
The logarithm bracket is constructed by the positive atanh series and its
geometric tail in the evidence, without a floating-point premise.

Write its affine return as V(x)=lambda*x+(1-lambda)*m0, lambda=2^-g.
Form W_N by repeating V N times and increasing the last exponent by one.
Its root is exactly

    m_N=(1-lambda^N)*m0/(2-lambda^N).

For lambda^N<=1/2 every phase lies between one third of the corresponding
base phase and that base phase. Consequently all labels lie in (u,v), where

    u=K/(18g_+) > 2^71,
    v=2K/g_- < 2^1000 < 2^18433/3.

Thus the numerical H condition holds. Every one-run has length one and its
real floor n_i+1>=4 holds. The unique exponent three makes W_N primitive.

There is a bound B on the length of **every** eligible F0-core in this family,
independent of N. Put c0=(u-F0)/(v-F0)>0 and choose
T=ceil(4/(c0*g_-)), B=TK-1. A base segment shorter than K has multiplier
less than two, so a segment of length at least TK has multiplier at most
2*lambda^T. Bernoulli's inequality gives

    2*lambda^T <= 2/(1+T*g_-/2) < c0.

An eligible core, however, must have multiplier at least
(x_end-F0)/(x_start-F0)>c0. Thus its length is at most B. This applies to
every cyclic cut, not merely the parsing algorithm's cut.

All unabsorbed runs have length one, so L=r. The core-count proof in L2995
uses only the numerical lower bound n_i>=33 and gives M<=40r-1 here.
Hence KN<(1+40B)r. Choose N greater than

    max(2/g_-, (1+40B)*(2^71+1)/(Fbar*K))

and congruent to three modulo four. Then every eligible parsing satisfies
rFbar-1>2^71. Even its exact-delta envelope rFbar/delta-1 cannot meet the
displayed verified-range criterion. An explicit such N and every bound are
retained in `shadow_cover_barrier.json`; the enormous word is specified by
its exact floor formula and repetition, not materialized or used as a
pretended finite census.

This really is a rational control: A=1 mod4, K=0 mod4, and its base numerator
is 3 mod5. The modified return has D_N=0 mod5 and S_N=1 mod5. Its denominator
therefore has a factor five after reduction. The base numerator modulo five
is computed by 16 exact floor-sum counts of i mod4 and floor(Ai/K) mod4.
That counting identity is checked against literal numerators at small totals.
A literal 31000-step instance with base totals 1585/1000 and N=31 verifies
the affine repetition and label-comparison identities; it has D_N=0 mod5,
S_N=2 mod5. No unrefereed irrationality or uniform equidistribution premise
enters this construction.

## Arithmetic repair and scope

[[theory/g0_cycles/L2996_closed_splice_determinant/_index|L2996's closing determinant excludes the entire repeated mechanical family for N>=2]].
The pure geometric cover upgrade is refuted by the rational family, while the
ordinary-source cover remains open. A source-conditioned theorem must actually
provide a paid core cover, a suitable small nonzero closing determinant, or a
different certificate. No theorem makes every high-cost word contain a useful
literal repetition. Moving either block changes every coefficient charge.
