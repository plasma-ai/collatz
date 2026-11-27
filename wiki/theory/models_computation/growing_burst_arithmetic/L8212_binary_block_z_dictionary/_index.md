---
name: theory/models_computation/growing_burst_arithmetic/L8212_binary_block_z_dictionary
title: "L8212: Two expanding block classes and their Z-number implications"
desc: "Two expanding block classes and their Z-number implications."
tags: []
sources: []
id: "L8212"
statement: "For the ordinary shortcut map T, existence of an infinite positive orbit concatenating 110 and 101 is equivalent to existence of positive integers g_j with 8g_(j+1)=9g_j+epsilon_j and epsilon_j in {0,1}. Existence of an infinite positive orbit concatenating 11110111000 and 11110110100 is equivalent to existence of positive integers g_j with 2048g_(j+1)=2187g_j+epsilon_j and binary epsilon. In each case such an orbit diverges. A positive real xi with {xi(p/q)^j}<1/q for every j>=0, for the corresponding p/q=9/8 or 2187/2048, implies the corresponding positive ordinary block orbit."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T20:43:07Z"
updated: 2026-10-28T20:53:04Z
---

# L8212: Two expanding block classes and their Z-number implications

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8212_binary_block_z_dictionary/_proof|_proof]]: The proof at the stated finite or conditional scope.

***

For the ordinary shortcut map T, existence of an infinite positive orbit concatenating 110 and 101 is equivalent to existence of positive integers g_j with 8g_(j+1)=9g_j+epsilon_j and epsilon_j in {0,1}. Existence of an infinite positive orbit concatenating 11110111000 and 11110110100 is equivalent to existence of positive integers g_j with 2048g_(j+1)=2187g_j+epsilon_j and binary epsilon. In each case such an orbit diverges. A positive real xi with {xi(p/q)^j}<1/q for every j>=0, for the corresponding p/q=9/8 or 2187/2048, implies the corresponding positive ordinary block orbit.



This is author-recorded, tier 0. The [proof](_proof.md) has no independent verification or Lean warrant.

## How to verify

Read the argument and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/evidence/_index|exact finite replay]]. The replay checks the stated finite witnesses and identities; it proves no unbounded source estimate.

## Roadmap

The stated proved result has no remaining obligation at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/_index|source-price repair sketch]] retains the open estimates needed for the infinite targets.
