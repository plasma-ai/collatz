---
name: theory/g2_divergence/L10278_fixed_window_pair_collapse
title: Fresh pair quality collapses in fixed postburst windows
desc: On an explicit arithmetic progression of ordinary Mersenne exponents, every fixed-window pair repeats the old row or has exponentially decaying quality.
tags: []
sources: []
id: L10278
statement: |
  For every integer H>=5 there exist integers m0>=3*H+6
  with m0=6 modulo 16, K>=4, and a constant C_H>0 such that
  for every m=m0+ell*2^K, ell>=0, and n=2^m-1, the whole
  actual T prefix through m-1+H stays at least n.
  For every pair of cuts m-1+t_i,m-1+t_j with
  0<=t_i<t_j<=H and a positive intervening odd count, and
  every integer dyadic weight, the evaluated original row is nonzero.
  Either its primitive row is (1,1) or (-1,-1), of quality 2^(m-1),
  or its quality is at most C_H*(2/3)^(m-1).
  This remains true after restricting to full-pd cuts.
  The sources vary with m; no fixed-source, divergence-conditioned
  or uniform full-pd existence assertion is made.
status: proved
tier: 0
depends_on: [L4913]
created: 2026-10-28T04:45:00Z
updated: 2026-10-28T05:00:54Z
---

# Fresh pair quality collapses in fixed postburst windows

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10278_fixed_window_pair_collapse/_proof|_proof]]: Complete author argument with original-height costs and the precise scope of the obstruction.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is complete at its stated scope. No independent examination or formal verification is asserted.

**Dependency.** [[theory/g2_divergence/L4913_original_pair_content/_index|L4913]] supplies the original pair content used in this argument.

**How to verify.** Read the proof and replay the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/original_pair_selection/evidence/_index|finite exact evidence]], including the original floor and full-future labels where claimed. Computation does not certify the universal proof or raise its standing.

## Roadmap

The stated proposition is complete at author standing. Its scope leaves source-dependent unbounded reselection open in the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/original_pair_selection/_index|whole-target pair sketch]]. No divergent positive orbit is excluded by this proposition alone.
