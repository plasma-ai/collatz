---
name: theory/models_computation/growing_burst_arithmetic/L11611_binary_zero_scale_scope
title: "The scale and carry scope of binary spanning"
desc: "The scale and carry scope of binary spanning."
tags: []
sources: []
id: L11611
statement: "Let one infinite positive integer path satisfy qy'=py+(p-q)e, with coprime p>q>=2 and e in {0,1}. Define K_N and f_N as in L11610. There is no unbounded increasing chain N_j with floor(3N_(j+1)/4)<=N_j on which all f_(N_j) vanish. Thus every such chain contains infinitely many nonzero-source scales, and there are arbitrarily large intervals (N,4N/3] on which every integer scale has nonzero f. If all integer scales N0 through M are zero scales and N0>=4, then with h=floor(3N0/4), (p/q)^(M+1-h)<=2h^(2+h/2). These facts do not assert nonvanishing at every sufficiently large scale or on every large interval. Separately, a universal all-binary-words spanning supply below the full source conductor would exclude positive exponentially growing integer paths at the same ratio for every nonzero integer carry, and fixed-denominator rational versions. A source-conditioned spanning theorem need not have that universal scope."
status: proved
tier: 0
depends_on: ["L11600", "L11610"]
created: 2026-10-29T12:10:00Z
updated: 2026-12-09T08:08:24Z
---

# The scale and carry scope of binary spanning

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L11611_binary_zero_scale_scope/_proof|_proof]]: Complete author argument at the stated scope.

***

Let one infinite positive integer path satisfy qy'=py+(p-q)e, with coprime p>q>=2 and e in {0,1}. Define K_N and f_N as in L11610. There is no unbounded increasing chain N_j with floor(3N_(j+1)/4)<=N_j on which all f_(N_j) vanish. Thus every such chain contains infinitely many nonzero-source scales, and there are arbitrarily large intervals (N,4N/3] on which every integer scale has nonzero f. If all integer scales N0 through M are zero scales and N0>=4, then with h=floor(3N0/4), (p/q)^(M+1-h)<=2h^(2+h/2). These facts do not assert nonvanishing at every sufficiently large scale or on every large interval. Separately, a universal all-binary-words spanning supply below the full source conductor would exclude positive exponentially growing integer paths at the same ratio for every nonzero integer carry, and fixed-denominator rational versions. A source-conditioned spanning theorem need not have that universal scope.

## Standing and verification

Author-recorded, tier 0. Read [[theory/models_computation/growing_burst_arithmetic/L11611_binary_zero_scale_scope/_proof|the complete argument]] and run [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/evidence/_index|the exact certificate checker]]. The finite checks are not independent review or a proof of an infinite Collatz exclusion.

## Scope and remaining question

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/directional_charge|directional construction and its cumulative gap]] places this result in the one-source proof sketch. No cofinal bounded-price estimate is asserted.

## Roadmap

The stated nonzero-source scale frequency and zero-run bounds are closed at author standing (tier 0; no independent review or Lean formalization). Establishing a source-conditioned cofinal spanning and bounded-price theorem in [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/directional_charge|the directional-charge sketch]] remains open.
