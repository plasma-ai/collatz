---
name: theory/g2_divergence/L10264_adjacent_native_bank_transport
title: Actual adjacent-return conductors and complete native bank images
desc: |
  Actual adjacent-return conductors and complete native bank images.
tags: []
sources: []
id: L10264
statement: |
  On one positive ordinary shifted source, let successive K=1 first-return
  anchors T_i have y_i=2^e_i q_i, b_i=3^e_i, N_i=T_i+e_i+1=T_(i+1),
  return state w_i and C_i=4w_i-3. For h=e_(i+1),
  2^(h+1)C_(i+1)=3^h C_i+3^(h+1)-2^(h+1), hence
   gcd(C_i,C_(i+1))=gcd(C_i,3^(h+1)-2^(h+1)).
  Every finite contiguous bank containing both full native root parameters has
  exact F_1 image in (leading coefficient,evaluation at the original z)
  coordinates m0 Z x 2^(N0-1)G Z, where m0=3a_(T0) and G=gcd_i C_i.
  For odd p and nu>=N0 the least scalar for (p,-2^nu-zp) is
  lcm(m0/gcd(m0,p),G), and it has an odd root. The proof also gives the
  exact least scalar and row price for two clock-aligned chosen directions.
  These image and transport identities do not supply a cofinal price bound.
status: proved
tier: 0
depends_on: [L10263]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T23:23:26Z
---

# Actual adjacent-return conductors and complete native bank images

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10264_adjacent_native_bank_transport/_proof|_proof]]: Complete author argument, original-source accounting and scope limits.

***

**Standing.** Author-recorded complete argument, tier 0. No independent
examination or formal verification is asserted. No infinite positive orbit is
excluded by this result.

Read [[theory/g2_divergence/L10264_adjacent_native_bank_transport/_proof|the proof with its exact hypotheses]].
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/evidence/_index|The finite executable evidence]] states the
checked domains, witnesses and limitations.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/_index|The original-source selection sketch]]
separates representation and complete payment from the open cofinal height
estimate.

## Roadmap

The stated result is complete at author standing. L528 and all three restricted
language exclusions remain open; the source-conditioned implication is marked
in the linked sketch.
