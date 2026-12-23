---
name: theory/spine_potential/L14473_linear_horizon_for_band_future_comparison
desc: |
  The quarter moment on a dyadic band contracts against the
  full future comparison through 0.906 times the band index
  for indices at least 2^32. This crosses the typical tilted
  destination height. Longer futures remain open.
tags: []
sources: []
id: L14473
statement: |
  Let d in {1,-1,5} and T_d(x)=x/2 for even x, (3x+d)/2
  for odd x on positive integers. Let a_i(x) count odd
  departures in i steps and lambda_i(x)=3^a_i(x)/2^i.
  Put B_K=[2^K,2^(K+1)), J(y)=floor(log2 y),
  u_i(K)=2^(-K) sum_(x in B_K) lambda_i(x)^(1/4).
  Weight x in B_K proportionally to lambda_K(x)^(1/4)
  and let p_K be the probability law of J(T_d^K(x)).
  For integers K>=2^32 and 1<=s<=453K/500,
  u_(K+s)(K)<=2^(-0.000012 K) sum_J p_K(J) u_s(J).
  [map: shortcut T_d]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T04:44:33Z
updated: 2026-12-23T04:56:43Z
---

# theory/spine_potential/L14473_linear_horizon_for_band_future_comparison

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L14473_linear_horizon_for_band_future_comparison/_proof|_proof]]: Count starts by odd totals at a few integer dates. Cut at
a maximum of the inverse slope or combine two later cuts.
Eight rational entropy tangents give an explicit margin.

[[theory/spine_potential/L14473_linear_horizon_for_band_future_comparison/evidence/_index|evidence/]]: Verify eight entropy tangents, the tilted binomial cost
and the common onset by rational inequalities.

***

**For $K\ge2^{32}$ the full comparison of
[[theory/spine_potential/L11958_uniform_band_future_comparison/_index|L11958]]
holds through $0.906K$ future steps with an exponentially
small ratio.**

## Statement

For $d\in\{1,-1,5\}$ use $T_d(x)=x/2$ for even positive
integers and $(3x+d)/2$ for odd ones. Let $a_i(x)$ count
odd departures in the first $i$ steps and put
$\lambda_i(x)=3^{a_i(x)}/2^i$. Write $J(y)=\lfloor\log_2 y\rfloor$
and $B_K=[2^K,2^{K+1})\cap\mathbb Z$. Define
$$
 u_i(K)=2^{-K}\sum_{x\in B_K}\lambda_i(x)^{1/4}.
$$
Choose $x$ in $B_K$ with mass proportional to
$\lambda_K(x)^{1/4}$ and let $p_K$ be the law of $J(T_d^K(x))$.
For integers $K\ge2^{32}$ and $1\le s\le453K/500$,
$$
 u_{K+s}(K)\le2^{-0.000012K}\sum_J p_K(J)u_s(J).
$$

## What it says

For $d=1$ the factor here is smaller than $9/10$, as required
in the stated range of L11958. The tilted mean of
$(\log_2 3)a_K$ is below $0.901K$. The proof pays for
destinations above that mean by keeping one binomial mass.
Every comparator on the right uses the full $s$ steps.

## What it does not give

The result leaves larger $s$ and the intervening finite bands
untreated. It supplies no uniform bound over all future dates
and gives no proof of nondivergence.

## What was on file and what is new

[[theory/spine_potential/L11959_dyadic_band_horizon_windows/_index|L11959]]
and L11960 give finite windows and the complete comparison
for band 9. The
[[research/spine_potential/late_source_green/band_renewal/failures|failed comparisons]]
include a positive cover with shorter clocks and an
absolute Fourier bound. Here the moment is compared directly.
The width estimate of L13735 is useful even without its finer
entropy charge at records. A finite partition at a maximizing
date gives a common explicit threshold.

**The search behind "new".** On 2026-12-23 the ledger,
band renewal research and the cards for L11958, L11959 and
L13735 were checked for the quarter moment, band futures,
linear horizons, the $0.906K$ cutoff and the record estimate.
The comparison concerns the corpus. No literature search was made.

## Standing

Proved at tier 0. Working notes on band futures supply the
horizon, rate and weights for combining cuts. A GPT-6.2 Astra
reader of those notes identified the issue at the binomial
mean and the need for uniform error control in the profile
argument. That reading was separate from this derivation.
Independence from the original writers is unknown. The card
author derived the finite proof, onset and rational bounds.
The reader did not check this version.

**Dependency roles.** None. The proof derives the width
bound, parity count and estimates directly.

## How to verify

In the [proof](_proof.md), check the period available at
each cut and the three cases for the maximizing date. The
[rational checks](evidence/_index.md) bound both endpoints of
each entropy tangent and verify the common margin.

## Roadmap

The remaining comparison must cover arbitrary future lengths.
Once the available period ends, charging every later departure
at the maximum odd weight loses the present saving.
