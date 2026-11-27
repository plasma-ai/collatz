---
name: theory/g2_divergence/L10267_free_odd_scalar_price_envelope
title: Free odd scalar and exact finite original-price envelopes
desc: |
  Free odd scalar and exact finite original-price envelopes.
tags: []
sources: []
id: L10267
statement: |
  Fix one positive ordinary shifted source z, anchor T, finite original window,
  and primitive target f=(p,-2^nu-zp) with p odd. Let
  A_j=(P_(T+j)(z),a_(T+j+1),P_(T+j+1)(z)) and b=(0,p,-2^nu).
  If the window admits an integral initial-root row with odd output scalar,
  then the infimum of ||c||_1/sigma over all such odd scalars and rows
  A c=sigma b equals min{||x||_1:A x=b}. In rank three a rational
  optimizer has at most three active columns. Including the actual last
  active clock j, minimization of (a_(T+j+1)+E_(T+j+1))||x||_1 over all
  triples computes the relaxed endpoint-paid envelope; it is attained by
  ordinary rows whenever an optimizing rational row has an odd clearing
  denominator. The nine specified source/window/target tests in the evidence
  have such attaining rows and exact dual certificates. Fixed reuse of the
  optimal dual need not survive the next actual level: source 61356 gives
  a factor 5/3 violation. No all-window plateau or cofinal estimate is proved.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T23:23:26Z
---

# Free odd scalar and exact finite original-price envelopes

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10267_free_odd_scalar_price_envelope/_proof|_proof]]: Complete author argument, original-source accounting and scope limits.

***

**Standing.** Author-recorded complete argument, tier 0. No independent
examination or formal verification is asserted. No infinite positive orbit is
excluded by this result.

Read [[theory/g2_divergence/L10267_free_odd_scalar_price_envelope/_proof|the proof with its exact hypotheses]].
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/evidence/_index|The finite executable evidence]] states the
checked domains, witnesses and limitations.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/_index|The original-source selection sketch]]
separates representation and complete payment from the open cofinal height
estimate.

## Roadmap

The stated result is complete at author standing. L528 and all three restricted
language exclusions remain open; the source-conditioned implication is marked
in the linked sketch.
