---
name: theory/models_computation/growing_burst_arithmetic/L8213_native_gamma_point_identification
title: "L8213: Identifying the native Gamma kernel with a polynomial root"
desc: "Identifying the native Gamma kernel with a polynomial root."
tags: []
sources: []
id: "L8213"
statement: "For every positive ordinary shortcut orbit, N>=2, L=floor(3N/4), b=N+1, g_j=3^(j-S_j), d_j=epsilon_j g_j, and every integer row A=sum_(i=0)^N a_i X^i annihilating d on b,...,b+L-1, sum a_i g_(b-i)=0 if and only if A(1/3)=0."
status: "refuted"
tier: 0
depends_on: []
created: "2026-10-28T20:43:07Z"
updated: 2026-10-28T20:53:04Z
---

# L8213: Identifying the native Gamma kernel with a polynomial root

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8213_native_gamma_point_identification/_refutation|_refutation]]: The refutation at the stated finite or conditional scope.

***

For every positive ordinary shortcut orbit, N>=2, L=floor(3N/4), b=N+1, g_j=3^(j-S_j), d_j=epsilon_j g_j, and every integer row A=sum_(i=0)^N a_i X^i annihilating d on b,...,b+L-1, sum a_i g_(b-i)=0 if and only if A(1/3)=0.



This is author-recorded, tier 0. The [refutation](_refutation.md) has no independent verification or Lean warrant.

## How to verify

Read the argument and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/evidence/_index|exact finite replay]]. The replay checks the stated finite witnesses and identities; it proves no unbounded source estimate.

## Roadmap

The stated refuted result has no remaining obligation at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/_index|source-price repair sketch]] retains the open estimates needed for the infinite targets.
