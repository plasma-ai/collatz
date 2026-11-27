---
name: theory/spine_potential/L1554_all_length_capped_optimal_family
desc: A complete dyadic-head classification and signed-cycle potentials prove capped optimality for every length on an infinite family of positive cylinders.
tags: []
sources: []
id: L1554
statement: |
  For the shortcut 3x+1 map, put U=110 and R=(10)^6 1. For every
  integer j>=4096, every positive integer n with literal parity word
  W_j=U^j R, and y=F_Wj(n), every positive integer predecessor word v
  ending at y with at most O=2j+7 odd steps satisfies
  A_v<=A_Wj=3^(2j+7)/2^(3j+13), regardless of its length.
  Equality is attained by W_j. Every prefix of each such realizer
  also has no improving predecessor whose odd count is at most that
  prefix's original odd count. All prefix clocks of W_j are at least one.
  Also, for every r>=1, q>=1, the source n=8^r q-5 follows U^r
  to y=9^r q-5 and has no improving predecessor at y with at most
  2r odd steps. These statements concern finite positive realizers,
  which vary with r or j; they assert no infinite positive orbit.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T04:03:00Z
updated: 2026-10-27T04:13:59Z
---

# theory/spine_potential/L1554_all_length_capped_optimal_family

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1554_all_length_capped_optimal_family/_proof|_proof]]: Complete integer-head reduction, a rederived signed reciprocal bound and two shifted potentials cover every incoming word under the odd cap.

***

The [proof](_proof.md) is complete at author standing. The [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/code_bridges/_index|source-selection argument]] places the result in its whole-conjecture sketch and states the remaining gap.

## Verification

Author-recorded, tier 0. No independent examination or proof-tier promotion is claimed. The [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/code_bridges/evidence/_index|standalone evidence]] reconstructs the exact finite certificates, ordinary realizers and controls. The written argument supplies every infinite quantifier; a finite replay does not establish convergence.

## Roadmap

The stated result is closed at author standing. A gain on some endpoint of every fixed ordinary source remains open; cycle exclusion is separate.
