---
name: theory/models_computation/burst_compression/L9974_cumulative_degree_partial_height/_proof
title: "Cumulative degree pays finitely many field directions \u2014 argument"
desc: "Exact author argument, with its mathematical scope and controls."
tags: []
sources: []
created: 2026-10-29T05:10:00Z
updated: 2026-10-29T05:10:00Z
---

# Cumulative degree pays finitely many field directions — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/conventions|the fixed-word conventions]].

Set Sigma=sum_{i=1}^n max_k Phi(i-k). The binary increment identity
Phi(h+1)-Phi(h)=h+epsilon_(M+h) gives

    Sigma <= sum_(i=1)^n binom(2n-i+1,2)=(7n^3-n)/6.

There are at most n(D+1)+Sigma coefficient equations, so
dim K_D >= (n+1)(D+1)-Sigma. Any function-field subspace of rank at
most j has degree-D coefficient dimension at most j(D+1): select j
ambient coordinate functions giving an injective projection. Consequently

    mu_j <= floor(Sigma/(n+1-j)).

The argument also follows from the minimal-index dimension formula and
the bound sum mu_i<=Sigma. Neither argument bounds mu_n quadratically.

For the height assertion, take a rational row-reduced polynomial basis,
with capacities s_i=max(0,D-mu_i+1), in decreasing order. A
function-field subspace of rank i has coefficient dimension at most the
sum of its i largest capacities, by injective projection to reduced-basis
coordinates. The weighted-minima proof of L9944 therefore works with zero capacities,
without assuming D>=mu_n. If eta_i is the first Euclidean radius
spanning i function-field directions, the successive minima satisfy

    product_i eta_i^s_i <= product_l lambda_l(M_D) <= B_D,
    log2 B_D <= (k/2)log2 k + (rank C_D/2)log2(2n+1).

Here k=dim K_D. The covolume bound uses independent original zero-one
equations, their row norms at most sqrt(2n+1), and the exact kernel
covolume identity. The integral minima are all at least one. No quotient
lift or image-index estimate is inserted into this argument.

For any fixed r, choose

    D=floor(Sigma/(n+2-r))+ceil(delta n^2), delta>0.

There are r function-field independent integral rows of degree <=D with

    log2 product H(R_i) = O(n log n / delta),
    D <= (7/6+delta)n^2+O_r(n).

The constants are uniform in the bits. For r=2 this pays the original
homogenization with leading margin 8.524304...-delta log2 9. **It does
not place the cheap rows outside a specified original pair line.**

Here the minimal indices are indexed from zero. The dimension estimate for all D, together with the reduced-basis dimension formula for large D, gives sum mu_i<=Sigma. For the chosen fixed r, the first r capacities are at least ceil(delta n^2)+1; raising their product of heights to this power and using the displayed bound proves the asserted O(n log n/delta) estimate. No selected-module equation may be omitted when applying this result to a proper submodule: the proposition itself concerns the full kernel.


For the full kernel rank used above, let b be the largest h in {0,1} with Phi(h)=0. At Y=0, columns 1-b,...,n-b form a triangular n-by-n matrix with diagonal one: Phi(h)>0 for h>b. Hence T has full row rank n and its polynomial kernel has rank n+1. The reduced polynomial basis and its predictable-degree property can be obtained by repeatedly cancelling a dependent leading vector; each operation lowers the sum of row degrees and terminates.
