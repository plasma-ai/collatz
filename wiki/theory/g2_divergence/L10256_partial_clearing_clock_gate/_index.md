---
name: theory/g2_divergence/L10256_partial_clearing_clock_gate
title: Clock compatibility and the finite left-bank horizon
desc: |
  Clock compatibility and the finite left-bank horizon.
tags: []
sources: []
id: L10256
statement: |
  Fix one positive ordinary shortcut source n, original cuts N_i<N_j with
  s_j>s_i and X_j odd, and positive literal partial-clearing rows at a common
  remaining conductor q>0, with odd unit numerators p_i,p_j and clearing
  clocks k_i,k_j, as defined in the proof. Put v_i=v2(X_i). For a nonzero
  original cancellation, divided by its complete coefficient gcd, unmatched
  clocks k_i-v_i != k_j imply precision nu<=N_j. If the clocks match, its
  primitive leading coefficient is odd and
  nu=N_j+v2((p_j/g)X_i/2^v_i-(p_i/g)X_j), g=gcd(p_i,p_j).
  A matched row requires a_j<=k_i(0)-v_i, where a_j is the right initial
  conductor and k_i(0) is the left first-integer clock. Consequently, on a
  divergent source a fixed finite bank of left cuts and cycle-donor offsets
  eventually supplies no row eligible at a moving positive-depth right
  first-return anchor. For binary macro boundaries N_j=7j,s_j=5j, eligibility
  requires ceil(3j/2)<=max_left(k_i(0)-v_i). Earlier-anchor lifts and moving
  both cuts are not excluded.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T18:06:11Z
---

# Clock compatibility and the finite left-bank horizon

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10256_partial_clearing_clock_gate/_proof|_proof]]: Clock compatibility and the finite left-bank horizon with all hypotheses and limitations.

***

**Standing.** Author-recorded complete argument, tier 0. No independent
examination or Lean verification is asserted. The finite checks do not prove
an infinite height estimate or exclude a divergent orbit.

Read [[theory/g2_divergence/L10256_partial_clearing_clock_gate/_proof|the complete argument]] and run
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/evidence/_index|the exact ordinary-source checks, including native controls]].



**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/_index|The source-clock selection sketch]] retains the
remaining cofinal primitive-height obligation separately from this result.

## Roadmap

The stated result is complete at author standing. The linked sketch describes
the missing source-conditioned content and original-height estimate.
