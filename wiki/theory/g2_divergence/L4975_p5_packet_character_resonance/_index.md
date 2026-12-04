---
name: theory/g2_divergence/L4975_p5_packet_character_resonance
title: "Coherent characters in mixed exchange packets"
desc: |
  L4975: Mixed current and next-depth differences do not give a universal square-root bound for every character of exchange packets.
tags: []
sources: []
id: L4975
statement: |
  For every t>=1 there is a ternary depth-two/three word packet consisting
  of t disjoint free23/32 pairs after prefix233, with fixed depth-two letters
  between pairs and a frozen terminal two, and an odd character xi modulo
  M=2^(J+4), for which the mixed current-row8/12 and first-next-depth2/3
  polynomial P(xi) of L4974 satisfies |P(xi)|>2^(t-2).
  In particular no universal finite C gives |P(xi)|<=C sqrt(2^t) for all
  such packets and all characters. This is an unweighted formal-character
  statement; it does not refute any actual interval-weighted count bound or
  bound after aggregation over all word orders of a full type.
status: proved
tier: 0
depends_on: [L4974]
created: 2026-10-27T22:06:32Z
updated: 2026-10-27T22:06:32Z
---

# Coherent characters in mixed exchange packets

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4975_p5_packet_character_resonance/_proof|_proof]]: Mixed current and next-depth differences do not give a universal square-root bound for every character of exchange packets.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is asserted.

**Dependency roles.** [[theory/g2_divergence/L4974_p5_bilateral_type_transfer/_index|L4974 supplies the exact packet phase product and its distinct binary valuations]].



The [proof](_proof.md) supplies the stated result. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/_index|The research argument distinguishes its use from the open uniform estimate]].

## Roadmap

The scoped character obstruction is complete. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/_index|Keep the literal window and sum all orders before estimating]].

**How to verify.** Read the proof and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/evidence/_index|the corpus-local finite evidence]]. Finite checks do not prove an asymptotic count.
