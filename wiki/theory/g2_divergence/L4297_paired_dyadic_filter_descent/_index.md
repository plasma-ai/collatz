---
name: theory/g2_divergence/L4297_paired_dyadic_filter_descent
title: "Dyadic filters giving strict descent on paired integer orbits"
desc: "Entire binary output, positivity and ordinary integrality turn a conditional real contraction into strict source descent."
tags: []
sources: []
id: L4297
statement: |
  Let v_t be positive integers satisfying 128v_(t+1)=243v_t-9+epsilon_t
  with epsilon_t in {0,1} for every t>=0. Let G be a finite polynomial
  in Z[1/2][X] with G(1)=1. Suppose delta_t=G(S)epsilon_t is in {0,1}
  for every t>=0 and 0<G(243/128)<1. Then w_t=G(S)v_t is a positive
  integer chain satisfying the same recurrence with delta in place of epsilon,
  w_t tends to infinity, and w_0<v_0. The states 36w_t-5 form a literal
  paired 32/23 shortcut orbit with cofinal pd times and bounded depth three.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T14:43:13Z
updated: 2026-10-26T14:57:14Z
---

# Dyadic filters giving strict descent on paired integer orbits

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4297_paired_dyadic_filter_descent/_proof|_proof]]: Exact argument, hypotheses, computational reduction and remaining scope.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
verification is asserted. The [full argument](_proof.md) and
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/evidence/_index|shared exact evidence]] state the proof and computational scope.

Entire binary output, positivity and ordinary integrality turn a conditional real contraction into strict source descent.

## Roadmap

The stated proposition is proved at author standing. It does not resolve
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/_index|the remaining original-source H2 operation and coverage problem]].

## How to verify

Read the proof and, from the repository root, run:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/evidence/main.py
~~~
