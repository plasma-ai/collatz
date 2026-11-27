---
name: theory/models_computation/growing_burst_arithmetic/L11607_native_price_increase/_proof
title: "Proof of L11607"
desc: "Complete author argument at the stated scope."
tags: []
sources: []
created: 2026-10-29T12:10:00Z
updated: 2026-10-29T12:10:00Z
---

# Proof of L11607

***

The input row is retained under kind `retained optimum`, source 27, N24 in `assets/native_rows.json` of [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/evidence/_index|the exact certificate checker]]. Only its feasibility and price are needed here, not the stronger label of optimality: Pmin(24)<=P0.

The exact input for the two new minima is in `assets/nested_prices.json`, records with source 27 and N26,N28, under `unrestricted_optimum`. For each record the verifier reconstructs the same original path through all required times, including every parity and the affine bank. It forms the full new T, the positive weights w_i=Y_(b-i) and the direction gamma_i=g_(b-i).

Each certificate gives a primitive integer a with T a=0 and gamma dot a>0, a positive rational value v=B(a)/(gamma dot a), and a rational vector eta with |eta_i|<=1. It supplies a full-rank basis of the rational kernel and verifies on every basis vector h that

    sum_i h_i w_i eta_i = v sum_i h_i gamma_i.

This implies B(h)>=v|Gamma(h)| for every real kernel vector. The retained integer a attains equality. Thus the same v is the optimum over real, rational and integer homogeneous directions. Dividing by the complete 2^L conductor gives Pmin(N); this equivalence clears every rational denominator rather than assuming an integral Gamma=1 row.

The verifier checks the two displayed exact ratios against the original primitive row. Both numerators exceed their denominators. Together with Pmin(24)<=P0, this proves the claimed strict increases without assuming the old row is optimal.

The retained records also certify joint-zero companion optima, minima on the entire preserved (Gamma,s) pair ray, and actual width growth from 837799,N80 to N82,N84. A third unrestricted strict increase is present at N84. These supporting comparisons identify why merely freeing the pair or adding columns does not restore the pointwise argument. They do not establish a lower growth rate along an infinite unchanged source.

All claimed lower bounds are rational subgradient certificates on whole kernels. Numerical optimization was used only to discover witnesses; the checker imports no numerical optimizer. Exact conductor, primitive content and original-offset checks accompany the primal rows. The finite scope is essential: none of these inequalities refutes a bounded cofinal price with a sufficiently large source-dependent constant.
