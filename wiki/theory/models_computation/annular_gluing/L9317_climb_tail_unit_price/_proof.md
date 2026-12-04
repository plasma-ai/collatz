---
name: theory/models_computation/annular_gluing/L9317_climb_tail_unit_price/_proof
title: "A sufficient price for one climb and falling tail: argument"
desc: "Exact author-recorded argument with its hypotheses and limitations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# A sufficient price for one climb and falling tail: argument

***

Write W_t=x_t(n_t-1). A valuation-1 edge preserves x(n+1).
The initial climb has the finite length v2(q+1)-1 and ends at an odd
q_prime at least 5 with q_prime=1 modulo 4. Its mass is at most
(3/2)W_u. Along a tail edge of valuation a>=2,

\[
W_{t+1}-W_t=x_t(4-2^a)/3\le0.
\]

Every nonterminal state has n>=3 and mass x(n+1)<=2W. At the last edge
into 1 the predecessor n=(2^a-1)/3 is at least 5, and

\[
\frac{x_{t+1}(1+1)}{x_t(n-1)}
=2+\frac{8}{3(n-1)}\le\frac83.
\]

Thus the mass at every state of the unit, including 1, is at most
(8/3)W_u. Each falling edge strictly lowers the positive integer, so the
tail is finite; this proves no bound on the number of subsequent units.

Three consecutive falling edges starting at n>=9 satisfy

\[
n_{t+3}\le(27n_t+37)/64\le n_t/2.
\]

A start below 9 cannot supply three such edges before reaching 1 or the
next rise: the only odd possibilities are 3,5,7, of which 3 and 7 rise
and 5 reaches 1. Consequently every complete group of three tail edges
lowers j by at least one. At time u+3k+r, 0<=r<=2, the clock t+8j
is at most u+8j(q_prime)-5k+r, hence at most u+8j(q_prime)+2.
The clock increases along the initial climb, so its maximum there is at
the top. Adding the two valid upper bounds proves the claim.

For the unit 5->1 the two actual costs are 21 and 22. The displayed
sufficient price is 86/3. Thus K=22 pays the unit but fails K>=86/3;
the price cannot be used as a necessary solvency criterion.

## Parameterized renewed bursts

Let m_k=(2^(6k+2)-13)/9 for k>=1 and fix, at that original,

\[
K_{\rm SR}(m)=3(m+5)+12\operatorname{bitlength}(m+5)+36.
\]

The first valuations are 1,2, giving
m -> (2^(6k+1)-5)/3 -> 2^(6k-1)-1. The second unit climbs 6k-2
times to u=6k, A_u=6k+1, q_prime=2*3^(6k-2)-1, with

\[
W_u=2^{6k+2}/9-2^{6k+2}/3^{6k}<m+13/9.
\]

Since 3^5<2^8, j(q_prime)<(48k-11)/5. The unit price is therefore
less than (8/3)m+(414/5)k-1586/135. Also bitlength(m+5)>=6k-1,
so K_SR>=3m+72k+39. Their difference exceeds
m/3-(54/5)k+6851/135, positive at k=1 and increasing because
m_(k+1)=64m_k+91. The first unit has W_top=m-1/3 and clock part
less than 8 bitlength(m+5)+11, which also leaves positive slack.
One original K_SR therefore pays both first units for every k; its
arbitrary later solvency remains open.

## Controls and integrality

This proof uses the positive integer states for the finite climb, falling
tail and small-state exceptions. Its tail inequality is specific to 3n+1:
under 5n+1, 7->9 has valuation 2 and increases W by 2x/5. No claim about
falling tails or skip-free jumps is imported to that map. A finite price
per unit also cannot pay arbitrarily many laps of a nontrivial cycle.
