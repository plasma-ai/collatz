---
name: theory/g2_divergence/L10262_ordinary_block_odd_coset_price
title: An exact odd-coset price criterion for three ordinary block languages
desc: |
  An exact odd-coset price criterion for three ordinary block languages.
tags: []
sources: []
id: L10262
statement: |
  Fix one positive ordinary n, z=n+1, whose infinite shortcut parity word
  belongs to one of the languages GE_bin={1101110,1110110},
  GE_9_8={110,101}, GE_2187_2048={11110111000,11110110100}, with 1 odd.
  Use all macro anchors in GE_bin, the cofinal 110 anchors in GE_9_8,
  or the cofinal 11110111000 anchors in GE_2187_2048. Set (m,S) to
  (4,11),(2,3),(4,5) respectively, N=T+S+m, and
  g0=gcd_(0<=l<=S) a_(T+l+m). The integer coefficient rows on
  0 through S with m evaluated zeros, odd coefficient sum, and
  Fm(z)=2^N*g0 modulo 2^(N+1)*g0 form a nonempty affine integer coset.
  Every such row has nonzero first failure at m, complete output gcd
  divisible by g0, and primitive precision N. If B_T is the least l1
  price within this exact coset before any division leaving it, its
  minimizing row has primitive height at most K*B_T and quality at least
  2^N/(K*B_T), where K is respectively 3^8*287/115,63,27*2491/139.
  Consequently unbounded 2^T/B_T would exclude the assumed source.
  Every row also obeys B(c)>=2^N/[(a_N/g0)*(z+E_N/a_N)]. No cofinal
  upper rate for B_T, and no exclusion of these languages, is proved.
status: proved
tier: 0
depends_on: [L10260, L10261]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T20:50:19Z
---

# An exact odd-coset price criterion for three ordinary block languages

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10262_ordinary_block_odd_coset_price/_proof|_proof]]: Explicit original coordinates, complete content and coefficient prices, with the precise applicability limits.

***

**Standing.** Author-recorded complete argument, tier 0. No independent
examination or formal verification is asserted. This is not an exclusion
of any infinite positive ordinary orbit.

Read [[theory/g2_divergence/L10262_ordinary_block_odd_coset_price/_proof|the complete argument]] and run
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/evidence/_index|the exact fixed-source evidence]].

**Dependency roles.** L10260 and L10261 supply the explicit nonempty paid banks. The cofinal head occurrences, uniform original-height bounds and consumer are proved directly here.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/_index|The whole source-selection sketch]] distinguishes
availability and full payment from the unresolved cofinal useful-price rate.

## Roadmap

The stated algebraic result is complete at author standing. The linked sketch
retains the source-conditioned rate and arbitrary bounded-depth coverage gaps.
