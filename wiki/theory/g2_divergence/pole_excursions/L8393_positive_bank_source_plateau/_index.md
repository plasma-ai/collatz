---
name: theory/g2_divergence/pole_excursions/L8393_positive_bank_source_plateau
title: "The saturated positive bank has an ordinary-source plateau"
desc: "The saturated positive bank has an ordinary-source plateau."
tags: []
sources: []
id: "L8393"
statement: "For a fixed positive integer n and Q=2^M>n^2, the minimum height a+b among nonzero a,b>=0 satisfying an+b=0 mod Q is floor(Q/n)+(Q mod n). Thus Q<=n H<Q+n^2 and log2(Q/H) tends to log2 n. If a,b>0 and gcd(a,b)=1 are required, then for Q>2n^2 the optimum uses the largest odd a with an<Q and b=Q-an; it satisfies Q<=n H<Q+2n^2. Consequently full rank, odd saturation and positivity of such a bank alone do not force unbounded precision-minus-height for one ordinary source."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-27T21:49:07Z
updated: 2026-10-27T21:49:07Z
---

# The saturated positive bank has an ordinary-source plateau

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L8393_positive_bank_source_plateau/_proof|_proof]]: Exact argument with ordinary guards, controls, and limitations.

***

**Statement.** For a fixed positive integer n and Q=2^M>n^2, the minimum height a+b among nonzero a,b>=0 satisfying an+b=0 mod Q is floor(Q/n)+(Q mod n). Thus Q<=n H<Q+n^2 and log2(Q/H) tends to log2 n. If a,b>0 and gcd(a,b)=1 are required, then for Q>2n^2 the optimum uses the largest odd a with an<Q and b=Q-an; it satisfies Q<=n H<Q+2n^2. Consequently full rank, odd saturation and positivity of such a bank alone do not force unbounded precision-minus-height for one ordinary source.

**Standing.** Author-recorded proof, tier 0. The conditional hypotheses and finite scopes below are part of the statement. No independent review, Lean warrant, or solution of L528 is claimed.



**Argument.** [The proof](_proof.md) gives the full deductions. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/ancestor_bridges/_index|The source-descent sketch explains the remaining acquisition and coverage obligations]].

## Roadmap

The stated result is complete at author standing. The unrestricted source supplier and the negative-cycle bridge remain open at their stated scopes.

## How to verify

Read the proof and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/ancestor_bridges/evidence/_index|the executable evidence contract]]. The finite checks certify the named witnesses and arithmetic constants; the written arguments carry the all-parameter conclusions.
