---
name: theory/models_computation/growing_burst_arithmetic/L8209_binary_root_removal
title: "L8209: Removing exact native-point factors from a binary kernel row"
desc: "Removing exact native-point factors from a binary kernel row."
tags: []
sources: []
id: "L8209"
statement: "Let p>q>=2 be coprime integers, beta=q/p, b>=0 and L>=1 be integers, and epsilon_0,...,epsilon_(b+L-1) be binary. Let K be the integer polynomial kernel of the convolution equations sum_i a_i epsilon_(k-i)=0 on k=b,...,b+L-1, with degree at most b. If A is a nonzero integer polynomial of degree at most b in K and ||A||_1<(p-q)q^L, then all factors pX-q can be removed successively over Z[X], leaving a nonzero polynomial A_* in the same kernel with A_*(beta)!=0 and ||A_*||_1<=||A||_1. For L=floor(3N/4), b=N+1, fixed p,q and all sufficiently large N, such an A_* exists with degree at most N and l1 norm at most (N+1)(N+2)^3."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T20:43:07Z"
updated: 2026-10-28T20:53:04Z
---

# L8209: Removing exact native-point factors from a binary kernel row

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8209_binary_root_removal/_proof|_proof]]: The proof at the stated finite or conditional scope.

***

Let p>q>=2 be coprime integers, beta=q/p, b>=0 and L>=1 be integers, and epsilon_0,...,epsilon_(b+L-1) be binary. Let K be the integer polynomial kernel of the convolution equations sum_i a_i epsilon_(k-i)=0 on k=b,...,b+L-1, with degree at most b. If A is a nonzero integer polynomial of degree at most b in K and ||A||_1<(p-q)q^L, then all factors pX-q can be removed successively over Z[X], leaving a nonzero polynomial A_* in the same kernel with A_*(beta)!=0 and ||A_*||_1<=||A||_1. For L=floor(3N/4), b=N+1, fixed p,q and all sufficiently large N, such an A_* exists with degree at most N and l1 norm at most (N+1)(N+2)^3.



This is author-recorded, tier 0. The [proof](_proof.md) has no independent verification or Lean warrant.

## How to verify

Read the argument and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/evidence/_index|exact finite replay]]. The replay checks the stated finite witnesses and identities; it proves no unbounded source estimate.

## Roadmap

The stated proved result has no remaining obligation at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/_index|source-price repair sketch]] retains the open estimates needed for the infinite targets.
