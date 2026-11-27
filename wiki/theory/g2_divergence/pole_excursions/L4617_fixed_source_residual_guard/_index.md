---
name: theory/g2_divergence/pole_excursions/L4617_fixed_source_residual_guard
title: "The full original residual unit and pole identities"
desc: "The full original residual unit and pole identities."
tags: []
sources: []
id: "L4617"
statement: "Fix an ordinary positive source n=6 mod 103 whose actual input begins W0=B U^65 E_i U^12 I from L4614, and its unchanged positive companion m=A(T^36(n)). Put Q=C(W0)+10*2^1032; W0 has length 1032 and weight 654, and v3(Q)=1. Writing v2(T^1032(n)+10)=3h+e, e in {1,2,3}, determines a positive unit v coprime to6 by 3^653*n+Q/3=206*2^(1031+3h+e)*v. After the h complete 011/111 blocks and the e-step residual, at tau=1032+3h+e, x_tau=c_e+103*3^(2h+e)*v, y_(tau-36)+1=(3^(12+3h+e)*v+1)/2, and the pole is c_e-103/3^(12+h), with (c_1,c_2,c_3)=(-5,-7,-10). In particular v has its specified residue modulo 3^653, and the next output odd run has length v2(3^(12+3h+e)*v+1)-1. Along any actual aligned continuation, c+1=P_n(K_n-K_m/gamma), gamma=(9/206)(3^23/2^36); cofinal bounded poles in two divergent ordinary histories imply kappa(m)=gamma*kappa(n)."
status: "proved"
tier: 0
depends_on: ["L4614", "L4676"]
created: "2026-10-27T08:24:35Z"
updated: 2026-10-31T21:28:12Z
---

# The full original residual unit and pole identities

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4617_fixed_source_residual_guard/_proof|_proof]]: Exact argument, original guards, controls and scope.

***

**Statement.** Fix an ordinary positive source n=6 mod 103 whose actual input begins W0=B U^65 E_i U^12 I from L4614, and its unchanged positive companion m=A(T^36(n)). Put Q=C(W0)+10*2^1032; W0 has length 1032 and weight 654, and v3(Q)=1. Writing v2(T^1032(n)+10)=3h+e, e in {1,2,3}, determines a positive unit v coprime to6 by 3^653*n+Q/3=206*2^(1031+3h+e)*v. After the h complete 011/111 blocks and the e-step residual, at tau=1032+3h+e, x_tau=c_e+103*3^(2h+e)*v, y_(tau-36)+1=(3^(12+3h+e)*v+1)/2, and the pole is c_e-103/3^(12+h), with (c_1,c_2,c_3)=(-5,-7,-10). In particular v has its specified residue modulo 3^653, and the next output odd run has length v2(3^(12+3h+e)*v+1)-1. Along any actual aligned continuation, c+1=P_n(K_n-K_m/gamma), gamma=(9/206)(3^23/2^36); cofinal bounded poles in two divergent ordinary histories imply kappa(m)=gamma*kappa(n).

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent verification or Lean warrant is claimed.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L4614_paid_off_language_g_departures/_index|L4614]] supplies the original paid prefix, slope and literal 011/111 transition; [[theory/g2_divergence/L4676_completed_carry_excess/_index|L4676]] supplies finite ordinary divergent completion and multiplier growth only for the final matching implication.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/residual_arithmetic/_index|The source-descent sketch]] gives the consequence and the remaining ordinary-source gap.

## Roadmap

The stated result is complete at author standing. It supplies no actual cofinal entrance or bounded-depth exit theorem for a divergent ordinary source.

## How to verify

Read the [argument](_proof.md) and replay [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/residual_arithmetic/evidence/_index|the owned exact evidence]]. Finite tests do not imply an infinite realization or an all-parameter speed estimate.
