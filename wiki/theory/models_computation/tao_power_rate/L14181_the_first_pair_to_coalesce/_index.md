---
name: theory/models_computation/tao_power_rate/L14181_the_first_pair_to_coalesce
desc: |
  For three distinct translates the first meeting of two
  sites with equal odd counts has tail asymptotic to a
  positive constant times n^(-3/2). A product of count
  differences gives the limit law for any fixed family.
tags: []
sources:
  - "u/lean_assurance_lab, The first counted merger in a family of Collatz trajectories, rStation 372, version 1, C1410"
id: L14181
statement: |
  Let U be Haar on the 2-adic integers and T(2x)=x,
  T(2x+1)=3x+2. For fixed k>=3 start at 3^a_i U+b_i
  with fixed integers a_i,b_i. Put Y_i(t)=2(a_i+J_i(t))-t
  where J_i counts odd inputs before t. Let sigma be the
  first date two sites and their Y values agree. Write
  p=k(k-1)/2 and V for the Vandermonde product. Then
  L=lim E|V(Y(t))| exists. On sigma>n the law of the
  sorted Y(n)/sqrt(n), restricted without renormalizing
  and multiplied by n^(p/2), tends weakly on the closed ordered
  chamber to L times V times standard Gaussian measure
  divided by the product of j! from j=0 to k-1. If L=0
  the survival tail is smaller than any inverse power.
  For all three distinct integer translates it is
  asymptotic to L n^(-3/2)/(4 sqrt(pi)) with L>0.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14135]
created: 2026-12-22T21:32:47Z
updated: 2026-12-22T21:32:47Z
---

# theory/models_computation/tao_power_rate/L14181_the_first_pair_to_coalesce

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14181_the_first_pair_to_coalesce/_proof|_proof]]: Control the expected absolute Vandermonde product on
successive time intervals. At the first count tie compare
the sites. Before a tie use independent Brownian motions
stopped on contact for the final interval.

***

**For three distinct translates the first pair coalesces
in finite mean time, but its moment of order $3/2$ diverges.**

## Statement

Let $U$ have independent fair binary digits. For $k\ge3$,
fix integers $a_i,b_i$, and start $T(2v)=v$, $T(2v+1)=3v+2$
at the $2$-adic integers $x_i=3^{a_i}U+b_i$. Let $J_t$ count
the odd inputs before time $t$ and put
$$
 Y_i(t)=2(a_i+J_t(x_i))-t.
$$
A pair coalesces when both its sites $T^t x_i$ and its
coordinates $Y_i(t)$ agree. Write $\sigma$ for the first
coalescence of any pair, $\infty$ if none. Let $p=\binom{k}2$,
$\Delta(z)=\prod_{i<j}(z_j-z_i)$ and $W=\{z_1<\cdots<z_k\}$.
Then $L=\lim_t\mathbb E|\Delta(Y(t))|$ exists and is finite.
For bounded continuous $F$ on $\overline W$, with increasing
rearrangement denoted by an up arrow,
$$
 \lim_n n^{p/2}\mathbb E[1_{\{\sigma>n\}}F(Y(n)^\uparrow/\sqrt n)]
   =\frac{L}{\prod_{j=0}^{k-1}j!}
     \int_W F(z)\Delta(z)\prod_i\frac{e^{-z_i^2/2}}{\sqrt{2\pi}}\,dz .
$$
When $L=0$ the tail is $O_A(n^{-A})$ for every $A>0$.
For each $k$ some choice of translates has $L>0$.
For $k=3$, $a_i=0$ and any distinct $b_i$,
$$
 \Pr(\sigma>n)\sim\frac{L}{4\sqrt{\pi}}n^{-3/2},\qquad L>0.
$$

## What it says

For three distinct translates the finite moments of positive
order are exactly those below $3/2$. For any fixed family with
$L>0$ the conditional limit of the ordered counts, centered
and scaled as above, is independent of the starting parameters.

## What it does not give

One cannot assume a positive limit for every distinct family.
Nine consecutive starts contain $8v+4,8v+5$, which reach
$3v+2$ after three steps with one odd departure each. The
first pair to coalesce need not give the time when all sites
agree.

## Standing

Proved, tier 0. The [proof](_proof.md) uses both bounds in
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
at pair restarts, and the large slope ratio estimate of the
accompanying paper.
The earlier exponent bound and the question about the critical
moment are in [rStation 372, C1410](https://rstation.ai/problems/collatz/papers/372).

## How to verify

Read `tracks_first_pair` and `tracks_product_stability` in
`paper/parts/p02_two_starts/several_tracks.tex`. Check the
unconditional exceptional probability before dividing by
survival. For three starts, check the sign of each outside
intercept after making the middle start divisible by $2^r$.
In the last Gaussian integral the common direction has mass one.

## Roadmap

The limit law, alternative for zero mass and three-start
moment threshold are proved.
