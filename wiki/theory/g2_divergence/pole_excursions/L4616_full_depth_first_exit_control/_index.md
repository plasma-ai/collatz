---
name: theory/g2_divergence/pole_excursions/L4616_full_depth_first_exit_control
title: "Exact first-exit selection and a conditional source-cost bound"
desc: "Exact first-exit selection and a conditional source-cost bound."
tags: []
sources: []
id: L4616
statement: "For ordinary positive shortcut orbits, D(y)<=3 log2(y+1), and the full envelope is determined by the first 13*bitlength(y+1) steps. For an integer W>=0, whenever D(y)>W, choose a maximizing future odd-run witness of offset j and depth d and advance j+d-floor(W/3) actual steps. Every skipped cut has full D>W. Repeating this operation, if it terminates, returns exactly the first full-D<=W exit. If e is the first full-D<=1440 cut at or after r on an ordinary positive orbit, and e exists, then K_m(e)/K_m(r)<8/7. More generally the factor is less than 1/(1-512*M^(-1/40)) when all pre-exit values are at least M and 512*M^(-1/40)<1. No termination or universal exit threshold is asserted."
status: proved
tier: 0
depends_on: [L4602, L6000]
created: 2026-10-27T02:59:36Z
updated: 2026-10-31T21:28:12Z
---

# Exact first-exit selection and a conditional source-cost bound

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4616_full_depth_first_exit_control/_proof|_proof]]: Complete-future witness jumps and the ordinary first-exit price lemma.

***

**Statement.** For ordinary positive shortcut orbits, D(y)<=3 log2(y+1), and the full envelope is determined by the first 13*bitlength(y+1) steps. For an integer W>=0, whenever D(y)>W, choose a maximizing future odd-run witness of offset j and depth d and advance j+d-floor(W/3) actual steps. Every skipped cut has full D>W. Repeating this operation, if it terminates, returns exactly the first full-D<=W exit. If e is the first full-D<=1440 cut at or after r on an ordinary positive orbit, and e exists, then K_m(e)/K_m(r)<8/7. More generally the factor is less than 1/(1-512*M^(-1/40)) when all pre-exit values are at least M and 512*M^(-1/40)<1. No termination or universal exit threshold is asserted.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent verification or Lean warrant is claimed. The [argument](_proof.md) supplies the exact scope.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L4602_finite_window_h2_transport/_index|L4602 supplies complete ordinary future-depth recognition]]; [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies the finite ordinary reciprocal estimate]].

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/off_language_exits/_index|The off-language exit sketch]] explains how this result changes the source-descent attempt and what remains open.

## Roadmap

The stated proposition is complete at author standing. Actual-source acquisition and cofinal bounded-full-depth exit supply remain open toward L528.

## How to verify

Read the argument. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/off_language_exits/evidence/_index|The shared evidence entry point]] replays the exact finite domains and states their limitations.
