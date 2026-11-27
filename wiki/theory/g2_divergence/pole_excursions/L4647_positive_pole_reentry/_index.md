---
name: theory/g2_divergence/pole_excursions/L4647_positive_pole_reentry
title: "Paid positive-pole reentry and its witness-overlap law"
desc: "A new literal return defeats raw multiplier descent between full-depth minima; bounded-burst repeats obey an exact growth-versus-overlap restriction."
tags: []
sources: []
id: "L4647"
statement: "At J=0,c=707, input 11000111010001001000101 and output 1^10 0^13 give an exact 23-step return to J=0,c=-200. Composing the 589-odd/338-zero excursion from c=-208 with this bridge and R(q) gives a closed return of length 1007+11q and common weight 626+7q, expanding exactly for q>=157. In any infinite formal concatenation of these returns the full output depth remains at least 60 throughout exactly when each q<=37; then every complete multiplier is at most 3^885/2^1414<1. A retained original positive pair using this reentry and a later 1250-run has successive full-depth minima with equal output depth 60, input depth at most 24 throughout, and positive raw log multiplier gain greater than 34. This refutes that raw local monotonicity, not a global source-conditioned coverage theorem."
status: "proved"
tier: 0
depends_on: ["L4640", "L4641", "L4642", "L4646"]
created: "2026-10-27T18:57:00Z"
updated: 2026-10-27T19:05:18Z
---

# Paid positive-pole reentry and its witness-overlap law

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4647_positive_pole_reentry/_proof|_proof]]: Exact argument, ordinary guards, controls and scope.

***

**Statement.** At J=0,c=707, input 11000111010001001000101 and output 1^10 0^13 give an exact 23-step return to J=0,c=-200. Composing the 589-odd/338-zero excursion from c=-208 with this bridge and R(q) gives a closed return of length 1007+11q and common weight 626+7q, expanding exactly for q>=157. In any infinite formal concatenation of these returns the full output depth remains at least 60 throughout exactly when each q<=37; then every complete multiplier is at most 3^885/2^1414<1. A retained original positive pair using this reentry and a later 1250-run has successive full-depth minima with equal output depth 60, input depth at most 24 throughout, and positive raw log multiplier gain greater than 34. This refutes that raw local monotonicity, not a global source-conditioned coverage theorem.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent review or Lean warrant is claimed.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L4640_complete_boundary_replenishment/_index|L4640 supplies R(q) and its exact counts]]; [[theory/g2_divergence/pole_excursions/L4641_covering_burst_charge_counterexample/_index|L4641 supplies the 589/338 excursion to the positive pole]]; [[theory/g2_divergence/pole_excursions/L4642_positive_pole_endpoint_charge/_index|L4642 supplies the exact overlap threshold across the preceding odd run]]; [[theory/g2_divergence/pole_excursions/L4646_full_depth_charge_counterexamples/_index|L4646 supplies the finite full-future certificate used for the ordinary counterexample]].

**Consequence.** A new literal return defeats raw multiplier descent between full-depth minima; bounded-burst repeats obey an exact growth-versus-overlap restriction. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/witness_charges/_index|The source-descent sketch states the remaining acquisition and coverage gaps]].

## Roadmap

The stated local result is complete at author standing. It supplies no actual-source occurrence theorem, infinite ordinary realization, or proof of L528.

## How to verify

Read the [proof](_proof.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/witness_charges/evidence/_index|the exact evidence contract and retained inputs]]. The written arguments supply the unbounded conclusions; finite replays certify only their specified ordinary witnesses.
