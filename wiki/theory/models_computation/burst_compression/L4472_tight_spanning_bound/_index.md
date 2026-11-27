---
name: theory/models_computation/burst_compression/L4472_tight_spanning_bound
title: "The first-minimum bound does not bound a spanning family"
desc: "An exact ternary projection divisor refutes the all-word all-order promotion of the tight rectangular bound."
tags: []
sources: []
id: L4472
statement: |
  For every infinite binary sequence epsilon and every n>=1, put
  C_j=sum_{i<j} epsilon_i, q=8/9, M=8n, d=2n, and let K be the rational
  kernel of sum_{k=0}^d r_k*q^(-k*i+k*(k+1)/2+C_{M+i-k}-C_{M+i})=0,
  1<=i<=n. Put B_n=((2n+1)^n*3^((7n^3+3n^2+2n)/3))^(1/(n+1)).
  Then K has n+1 rationally independent integral vectors, each of
  sup norm at most B_n.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T23:06:14Z
updated: 2026-10-27T23:16:45Z
---

# The first-minimum bound does not bound a spanning family

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4472_tight_spanning_bound/_refutation|_refutation]]: Every vector using the last coordinate pays a factor 3^20, exceeding the tight counting bound.

***

**Statement.** For every infinite binary sequence epsilon and every n>=1, put C_j=sum_{i<j} epsilon_i, q=8/9, M=8n, d=2n, and let K be the rational kernel of sum_{k=0}^d r_k*q^(-k*i+k*(k+1)/2+C_{M+i-k}-C_{M+i})=0, 1<=i<=n. Put B_n=((2n+1)^n*3^((7n^3+3n^2+2n)/3))^(1/(n+1)). Then K has n+1 rationally independent integral vectors, each of sup norm at most B_n.

**Current verification record.** Author-recorded, tier 0. The [complete refutation](_refutation.md) has no independent review or formal verification.

**Evidence.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/evidence/_index|exact finite checks]] retain the original local equations, full evaluated denominators and gcds, and the precise finite coverage. They do not independently verify the infinite arguments.

## Roadmap

The displayed all-word, all-order statement is refuted. This does not refute cofinal tight spanning along each infinite word, or a larger bound with a positive paid margin. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/_index|repaired selection sketch]] states both surviving directions.
