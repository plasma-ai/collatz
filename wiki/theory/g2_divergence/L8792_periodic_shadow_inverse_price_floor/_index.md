---
name: theory/g2_divergence/L8792_periodic_shadow_inverse_price_floor
title: "Periodic paired shadows have a positive dyadic inverse-price floor"
desc: "Periodic paired shadows have a positive dyadic inverse-price floor."
tags: []
sources: []
id: L8792
statement: |
  Fix a periodic code in the motifs 1101110 and 1110110, and its paired
  B affine construction. At the B target after K blocks, consider every
  inverse word of length L and odd count A whose affine source is integral
  on the whole binary source cylinder, with no additional odd-modulus
  guard. Its relative B price is lambda=2^(L-7K)*3^(5K-A). There exists
  epsilon>0, depending only on the periodic code, such that lambda>=epsilon
  for every K and every such inverse word. In particular uniform dyadic
  inverse-price decay over all paired symbolic codes is false.
status: proved
tier: 0
depends_on: ["L4500"]
created: 2026-10-28T17:30:00Z
updated: 2026-10-28T17:42:41Z
---

# Periodic paired shadows have a positive dyadic inverse-price floor

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L8792_periodic_shadow_inverse_price_floor/_proof|_proof]]: Argument, hypotheses and limits at author standing.

***

**Standing.** Author-recorded by Plasma AI, tier 0. No independent
review or formal verification is claimed. This is a scoped intermediate
result; L528 and GE_bin remain open.

**Dependency role.** [[theory/g2_divergence/L4500_restricted_return_phase_descent/_index|L4500 supplies the B block intertwining]]. The inverse-path bound is proved here, with its whole-cylinder restriction explicit.

## How to verify

Read the [argument](_proof.md). The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/evidence/_index|shared exact
evidence]] reconstructs the finite controls and calibrations. Its finite
success is not a substitute for the infinite argument.

## Roadmap

There is no remaining gap in this scoped statement at its recorded author
standing. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/_index|original-payment sketch]] keeps the unproved
whole-future supplier and the permitted repairs separate.
