---
name: theory/models_computation/growing_burst_arithmetic/L8193_binary_toeplitz_height_obstruction
title: "L8193: Exponential height in a binary Toeplitz kernel"
desc: "A fixed-aspect binary Toeplitz family has a recurrence component whose nonzero integral vectors have exponential height."
tags: []
sources: []
id: "L8193"
statement: "For an integer t>=1 put N=5(t+1), M=6(t+1), and let epsilon_0,...,epsilon_(M-1) be binary with ones exactly at N+1,N-1,N-2. Let T_(h,i)=epsilon_(N+1+h-i) for 0<=h<t and 0<=i<=N. Every a in ker_Z T whose first t+3 coordinates are not all zero satisfies H^3>(7/5)^t/43, where H=max_(0<=i<=N)|a_i|. Consequently, at this fixed aspect M/N=6/5, no uniform polynomial in N bounds the maximum coefficient of an integral family spanning ker_R T."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-12-09T08:08:24Z
---

# L8193: Exponential height in a binary Toeplitz kernel

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8193_binary_toeplitz_height_obstruction/_proof|_proof]]: The expanding conjugate and two contracting conjugates give an integral-norm height lower bound.

***

For an integer t>=1 put N=5(t+1), M=6(t+1), and let epsilon_0,...,epsilon_(M-1) be binary with ones exactly at N+1,N-1,N-2. Let T_(h,i)=epsilon_(N+1+h-i) for 0<=h<t and 0<=i<=N. Every a in ker_Z T whose first t+3 coordinates are not all zero satisfies H^3>(7/5)^t/43, where H=max_(0<=i<=N)|a_i|. Consequently, at this fixed aspect M/N=6/5, no uniform polynomial in N bounds the maximum coefficient of an integral family spanning ker_R T.

This is author-recorded, tier 0. The [proof](_proof.md) uses a nonzero
algebraic-integer norm, independently of finite computations. The
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/digit_series/_index|digit-series argument]]
uses this obstruction to separate a short-vector estimate from a short-basis
estimate. The family has many short vectors in zero columns and does not
refute the existence of one useful short direction.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/evidence/_index|finite evidence]]
reconstructs the recurrence kernels at t=8,16,32,64,128 and verifies the
Toeplitz representation and the displayed height inequality. These are
changing finite words, not prefixes of a demonstrated infinite positive
Collatz orbit. No source-conditioned divergence estimate is refuted.

## Roadmap

The stated fixed-aspect binary Toeplitz exponential-height obstruction is closed at author standing (tier 0; no independent review or Lean formalization). Constructing a single useful short direction (rather than a short full basis) for actual native sources in [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/digit_series/_index|the digit-series argument]] remains open.
