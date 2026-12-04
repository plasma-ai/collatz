---
name: theory/models_computation/annular_gluing/L9306_mixed_falling_continuation/_proof
title: "Proof of one-bank payment after a mixed exit"
desc: "Complete author-recorded argument at the exact scope of the owning statement."
tags: []
sources: []
created: 2026-10-28T14:00:00Z
updated: 2026-10-28T14:00:00Z
---

# Proof of one-bank payment after a mixed exit

***

## The original scale and the exit

Write x=2^A/3^t, S=xn and W=x(n-1). On an edge of valuation a,

\[
 W_{t+1}-W_t=\frac{x_t(4-2^a)}3.
\]

Thus W does not increase on an edge a>=2. Under the stated clock premise,
L9304 proves that the first incompatible edge e exists, that the preceding
path has mass S+x<2(p+5), and that at its endpoint q,

\[
 S_e<p+5,\qquad e+8j(q)<12L+24.
\]

If q=1, stop. Otherwise put W_e=x_e(q-1)<p+5 and retain the actual x_e;
no center or original is chosen again.

## Falling and terminal mass

At any nonterminal point of the following falling tail, n>=3 and
x(n+1)<=2x(n-1)<=2W_e. If a falling edge reaches 1, its predecessor
is an odd n>=5 with 3n+1=2^a. Consequently

\[
 x_{t+1}=W_t\frac{3n+1}{3(n-1)}\le\frac43W_e,
 \qquad x_{t+1}(1+1)\le\frac83W_e.
\]

This does not divide by the terminal quantity n_next-1. An optional
valuation-1 edge preserves x(n+1) exactly. Therefore every mass on the
entire stopped extension is less than 3(p+5).

## Integer height and time

For a>=2, n_next-1<=(3/4)(n-1). Three such edges give
n_new-1<(n_old-1)/2. Since both endpoints are odd integers, this forces
n_new<n_old/2, so j drops by at least one. The remaining zero, one or
two falling edges do not increase j. Hence for r=3u+v falling edges,
0<=v<=2,

\[
 r+8(j(n_r)-j(q))\le3u+v-8u\le2.
\]

An infinite falling tail is impossible on positive odd integers. If it
ends above 1, the next valuation-1 edge increases j by at most one and
adds at most 9 more clock units. Thus every priced prefix satisfies

\[
 t+8j(n_t)<12L+35.
\]

Together with mass<3(p+5), this proves H>=S+x for the stated integer K.
Its decrement is the displayed exact signed cost. L9283 therefore applies
to every completed chart or climb whose endpoint lies in the priced path.
It gives no price for a climb extending beyond the final rise.

## Integrality and controls

The three-edge height drop uses ordinary odd integrality, not only a
real contraction. The affine mass formulas alone do not supply the
source-clock premise. On 3n-1 the sign in the W increment changes; on
5n+1 a valuation-2 edge need not fall. The repeated native cycles through
5 and 17 for 3n-1 and through 13 and 17 for 5n+1 have unbounded time and
are not covered by this finite stopped conclusion.
