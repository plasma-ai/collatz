---
name: theory/models_computation/growing_burst_arithmetic/L8206_finite_binary_path_bound
title: "L8206: A finite Hadamard exclusion for binary carry paths"
desc: "A finite Hadamard exclusion for binary carry paths."
tags: []
sources: []
id: "L8206"
statement: "Let p>q>=2 be coprime integers, r=p/q, and H(t)=(t+1)^((t+1)/2)/2^t for t>=0. Let B>=2, N_s>=N_0>=3 be integers. If H(N-1) B sum_(j=1)^(N+1) r^j < q^(N-1) for every integer N in [N_0,N_s], and r^(N_s-2N_0+1)>2(N_0-1)^2 H(N_0-2), then no positive integer path q y_(j+1)=p y_j+(p-q)epsilon_j, epsilon_j in {0,1}, with y_0+1<=B lasts 2N_s transitions."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T20:43:07Z"
updated: 2026-10-28T20:53:04Z
---

# L8206: A finite Hadamard exclusion for binary carry paths

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8206_finite_binary_path_bound/_proof|_proof]]: The proof at the stated finite or conditional scope.

***

Let p>q>=2 be coprime integers, r=p/q, and H(t)=(t+1)^((t+1)/2)/2^t for t>=0. Let B>=2, N_s>=N_0>=3 be integers. If H(N-1) B sum_(j=1)^(N+1) r^j < q^(N-1) for every integer N in [N_0,N_s], and r^(N_s-2N_0+1)>2(N_0-1)^2 H(N_0-2), then no positive integer path q y_(j+1)=p y_j+(p-q)epsilon_j, epsilon_j in {0,1}, with y_0+1<=B lasts 2N_s transitions.



This is author-recorded, tier 0. The [proof](_proof.md) has no independent verification or Lean warrant.

## How to verify

Read the argument and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/evidence/_index|exact finite replay]]. The replay checks the stated finite witnesses and identities; it proves no unbounded source estimate.

## Roadmap

The stated proved result has no remaining obligation at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/_index|source-price repair sketch]] retains the open estimates needed for the infinite targets.
