---
name: theory/g2_divergence/pole_excursions/L4635_positive_pole_growth_charge
title: "Confined positive poles charge an output odd segment"
desc: "Confined positive poles charge an output odd segment."
tags: []
sources: []
id: "L4635"
statement: "During a literal paired output-odd segment of length L, let the pole follow the input shortcut bits and suppose epsilon<=c_i<=M for every i=0,...,L, with epsilon>0. If O is the input odd count and P=3^O/2^L, then P<=(M/epsilon)*(3M/(3M+1))^O. Equivalently, with delta=1-log2(3)/log2(3+1/M)>0, log2(P)<=-delta*L+(1-delta)*log2(M/epsilon). The statement is conditional on the whole positive window and does not bound growth between such segments."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T14:00:00Z"
updated: 2026-10-27T14:11:41Z
---

# Confined positive poles charge an output odd segment

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4635_positive_pole_growth_charge/_proof|_proof]]: Exact argument, integrality, controls and scope.

***

**Statement.** During a literal paired output-odd segment of length L, let the pole follow the input shortcut bits and suppose epsilon<=c_i<=M for every i=0,...,L, with epsilon>0. If O is the input odd count and P=3^O/2^L, then P<=(M/epsilon)*(3M/(3M+1))^O. Equivalently, with delta=1-log2(3)/log2(3+1/M)>0, log2(P)<=-delta*L+(1-delta)*log2(M/epsilon). The statement is conditional on the whole positive window and does not bound growth between such segments.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent review or Lean warrant is claimed.

**Dependency roles.** The proof is self-contained.

**Consequence.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/reset_returns/_index|The original-source argument]] states how this result changes the exit construction and which coverage inputs remain open.

## Roadmap

The stated result is complete at author standing. Cofinal paid acquisition and later uniformly bounded full-depth exits on a prescribed divergent ordinary source remain open.

## How to verify

Read the [proof](_proof.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/reset_returns/evidence/_index|replay the exact owned evidence at its stated finite scope]]. The executable checks do not supply an infinite ordinary source or prove L528.
