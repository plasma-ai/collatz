---
name: theory/g2_divergence/pole_excursions/L4611_paid_companion_future_obstructions
title: Paid fixed companions can fail every specified shallow cut
desc: Paid fixed companions can fail every specified shallow cut.
tags: []
sources: []
id: L4611
statement: 'For the positive ternary shortcut map there are originally paid ordinary

  finite input families with full input depth envelope twelve and strict

  original completion ratio below 9/10, but unbounded output depth envelopes:

  (i) for every r>=1, on input B U^r11111, the two original sources 9(n+1)/32-1 and

  17(n+1)/32-1 both have D(36)>=33r-3;

  (ii) for every k>=0 and h>=1, after B U^k, the L4610 inverse-paid endpoint with future input

  1111(011)^h11111 has D>=9h-5;

  (iii) for every r>=1, the fixed original F companion, F(x)=(9x-247)/16, on input

  B U^40 Q Z^r11111, where Q is the 22-step negative preperiod of -1801/9

  to -25 and Z=11101110001, has D_m(11k)>=33r-852+22k at every

  0<=k<40, while all input cuts 36+11k are pd of depth four.

  Each family has arbitrarily large ordinary terminal completions.

  These are finite families with varying original input, not divergent

  ordinary counterexamples or obstructions to every cofinal selection.'
status: proved
tier: 0
depends_on:
- L4610
created: 2026-10-27T00:38:47Z
updated: 2026-10-27T00:38:47Z
---

# Paid fixed companions can fail every specified shallow cut

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4611_paid_companion_future_obstructions/_proof|_proof]]: Exact argument and scope of L4611.

***

**Statement.** For the positive ternary shortcut map there are originally paid ordinary
finite input families with full input depth envelope twelve and strict
original completion ratio below 9/10, but unbounded output depth envelopes:
(i) for every r>=1, on input B U^r11111, the two original sources 9(n+1)/32-1 and
17(n+1)/32-1 both have D(36)>=33r-3;
(ii) for every k>=0 and h>=1, after B U^k, the L4610 inverse-paid endpoint with future input
1111(011)^h11111 has D>=9h-5;
(iii) for every r>=1, the fixed original F companion, F(x)=(9x-247)/16, on input
B U^40 Q Z^r11111, where Q is the 22-step negative preperiod of -1801/9
to -25 and Z=11101110001, has D_m(11k)>=33r-852+22k at every
0<=k<40, while all input cuts 36+11k are pd of depth four.
Each family has arbitrarily large ordinary terminal completions.
These are finite families with varying original input, not divergent
ordinary counterexamples or obstructions to every cofinal selection.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No
independent verification or Lean warrant is claimed. The
[argument](_proof.md) gives the hypotheses, proof and limitations.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L4610_cycle_inverse_payment_bound/_index|L4610 supplies the guarded inverse source and exact original budget in part (ii)]].

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned/_index|The source-conditioned selection sketch]]
states the actual-source coverage gap that remains toward L528.

## Roadmap

The stated proposition is complete at author standing. It does not
supply cofinal certificates on an arbitrary divergent H2 source.

## How to verify

Read the argument. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned/evidence/_index|shared evidence page]]
states the finite checks and their limitations.
