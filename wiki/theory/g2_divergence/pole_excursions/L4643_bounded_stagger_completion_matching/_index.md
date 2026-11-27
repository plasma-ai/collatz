---
name: theory/g2_divergence/pole_excursions/L4643_bounded_stagger_completion_matching
title: "Cofinal bounded ties at finitely many staggers force matching"
desc: "Completion matching is necessary for these ties, but it neither supplies recurrence nor classifies all later exits."
tags: []
sources: []
id: "L4643"
statement: "Let n,m be divergent ordinary positive shortcut sources, rho>0 fixed, and let cofinal clocks t_i,s_i carry ties y_(s_i)+1=a_i(x_(t_i)-c_i), where a_i is in rho*3^Z, the staggers t_i-s_i lie in a finite set, and |c_i+1| is uniformly bounded. Then q_i=a_i P_n(t_i)/P_m(s_i) is eventually constant, equals kappa(m)/kappa(n), and the staggers are eventually constant; consecutive late ties propagate as exact affine word identities, with no time-gap bound. The same conclusion holds instead for shifted ties 4y+1=a_i(4x+1)+d_i with uniformly bounded |d_i|/a_i. These are necessary conditions, not occurrence or converse bounded-pole claims."
status: "proved"
tier: 0
depends_on: ["L3924", "L4676", "L6000"]
created: "2026-10-27T16:30:00Z"
updated: 2026-11-01T00:44:32Z
---

# Cofinal bounded ties at finitely many staggers force matching

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4643_bounded_stagger_completion_matching/_proof|_proof]]: Exact argument, ordinary guards, controls and limitations.

***

**Statement.** Let n,m be divergent ordinary positive shortcut sources, rho>0 fixed, and let cofinal clocks t_i,s_i carry ties y_(s_i)+1=a_i(x_(t_i)-c_i), where a_i is in rho*3^Z, the staggers t_i-s_i lie in a finite set, and |c_i+1| is uniformly bounded. Then q_i=a_i P_n(t_i)/P_m(s_i) is eventually constant, equals kappa(m)/kappa(n), and the staggers are eventually constant; consecutive late ties propagate as exact affine word identities, with no time-gap bound. The same conclusion holds instead for shifted ties 4y+1=a_i(4x+1)+d_i with uniformly bounded |d_i|/a_i. These are necessary conditions, not occurrence or converse bounded-pole claims.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent review or Lean warrant is claimed.

**Dependency roles.** [[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924 supplies the finite positive completions]]; [[theory/g2_divergence/L4676_completed_carry_excess/_index|L4676 supplies the divergence of P_n(t)]]; [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies the finite reciprocal bound on nonrepeating segments]].

**Consequence.** Completion matching is necessary for these ties, but it neither supplies recurrence nor classifies all later exits. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/complete_excursions/_index|The original-source argument records the remaining coverage gap]].

## Roadmap

The stated result is complete at author standing. It supplies no cofinal occurrence theorem or proof of L528.

## How to verify

Read the [proof](_proof.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/complete_excursions/evidence/_index|replay the owned evidence at its stated scope]].
