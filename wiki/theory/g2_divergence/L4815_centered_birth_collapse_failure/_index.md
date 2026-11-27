---
name: theory/g2_divergence/L4815_centered_birth_collapse_failure
title: "Centering before a one-direction collapse still loses the cycle gain"
desc: "On source 1, a centered residual direction captures a vanishing fraction of the exact Schur gain over long windows from cut 4, whereas one separated lag pair keeps positive gain."
tags: []
sources: []
id: L4815
statement: |
  Use the source-1 coherent spaces of L4807 with V=2, old cut A=4,
  fixed r>=0 and lambda=4^(-r). At even new cut B, partition the Gram
  matrix into the old support and all new columns as (A_o,K; K*,D).
  Set q_o=A_o^(-1)e_0, b_o=1-e_0*q_o, Sigma=D-K*A_o^(-1)K,
  z=K*q_o (here K* denotes the adjoint), Gamma=z*Sigma^(-1)z and
  g_c=||z||^4/(z*Sigma z), with g_c=0 if z=0.
  The optimal trial along the centered new direction -z has cost b_o-g_c.
  As even B tends to infinity, g_c tends to zero, b_o tends to 1,
  and Gamma is bounded below by a trial gain tending to 2/(3+4lambda).
  In particular g_c/Gamma tends to zero and the collapsed cost tends
  to 1 for each fixed r. This excludes a uniform positive fraction
  bound for this direction on arbitrary long windows from cut 4;
  it does not exclude several directions or intervening bank updates.
status: proved
tier: 0
depends_on: [L4807]
created: 2026-10-27T14:18:00Z
updated: 2026-10-27T14:29:14Z
---

# Centering before a one-direction collapse still loses the cycle gain

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4815_centered_birth_collapse_failure/_proof|_proof]]: Author proof of L4815: On source 1, a centered residual direction captures a vanishing fraction of the exact Schur gain over long windows from cut 4, whereas one separated lag pair keeps positive gain.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or formal verification is claimed.

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/_index|The retained phase-bank argument]] explains this result's role in the open logarithmic mass supplier.

The [proof](_proof.md) gives the argument. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/evidence/_index|shared exact evidence]] reconstructs the finite witnesses and controls; finite checks do not prove the uniform or asymptotic assertions.

## Roadmap

The stated proposition is complete at author standing. The uniform actual-source supplier remains open in L4817.
