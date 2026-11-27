---
name: theory/models_computation/growing_burst_arithmetic/L8211_pointwise_height_repeat_dichotomy
title: "L8211: A pointwise binary height-or-repeat dichotomy"
desc: "A pointwise binary height-or-repeat dichotomy."
tags: []
sources: []
id: "L8211"
statement: "For every N>=2, put L=floor(3N/4), M=N+L, and let e_0,...,e_M be binary. Let K be the rational kernel of (e_(k-i)) for N+1<=k<=M, 0<=i<=N. Either K has an integer rational-spanning family of coefficient height at most 8^(N+L)/(9^N 2^(N/4)), or there are equal length-k blocks starting at 0<=i<j with j+k-1<=M and 8^k(8/9)^j>=2^(N/4)."
status: "refuted"
tier: 0
depends_on: []
created: "2026-10-28T20:43:07Z"
updated: 2026-10-28T20:53:04Z
---

# L8211: A pointwise binary height-or-repeat dichotomy

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8211_pointwise_height_repeat_dichotomy/_refutation|_refutation]]: The refutation at the stated finite or conditional scope.

***

For every N>=2, put L=floor(3N/4), M=N+L, and let e_0,...,e_M be binary. Let K be the rational kernel of (e_(k-i)) for N+1<=k<=M, 0<=i<=N. Either K has an integer rational-spanning family of coefficient height at most 8^(N+L)/(9^N 2^(N/4)), or there are equal length-k blocks starting at 0<=i<j with j+k-1<=M and 8^k(8/9)^j>=2^(N/4).



This is author-recorded, tier 0. The [refutation](_refutation.md) has no independent verification or Lean warrant.

## How to verify

Read the argument and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/evidence/_index|exact finite replay]]. The replay checks the stated finite witnesses and identities; it proves no unbounded source estimate.

## Roadmap

The stated refuted result has no remaining obligation at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/_index|source-price repair sketch]] retains the open estimates needed for the infinite targets.
