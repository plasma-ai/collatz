---
name: theory/g0_cycles/L2356_doubled_threshold_fixed_core
desc: "A fixed normal core has a finite exact certificate covering all heights, arbitrary appended ones and doubled terminal valuations."
tags: []
sources: []
id: L2356
statement: |
  Fix a word gamma of positive integers, length r, total E, and
  excess delta=E-r. Pull the reference 1 backwards through
  x -> (3x-1)/2^a for its letters and write the unreduced result p/q,
  q=3^r. Let H>=1 and k>=0 be integers. For an odd crossing seed
  0<3v<2^H-1 under x -> oddpart_signed(3x-(2^H-1)), where the
  signed odd part divides by the exact power of two, suppose the
  valuation itinerary is gamma, then k ones, then ell>=2H+2. Put
  m=r+k+1. Necessarily m+delta<H+log2(p) and
  (4/3)^H<p^(log2(3))/(2*q*3^delta). These bounds give the finite
  exact decision procedure in the proof. It excludes every such event
  for the 245 distinct cores consisting of all words of length at most
  four over {1,2,3} and (1^(J-1),2) for 1<=J<=128.
  The conclusion also holds for forcing d|2^H-1 by odd scaling.
  For d=(2^H-1)/g the corresponding necessary bounds gain
  -log2(g) and the factor g^(-log2(3)), respectively.
  No core-independent bound or exclusion of arbitrary mixed cores is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:44:50Z
updated: 2026-10-27T15:55:02Z
---

# theory/g0_cycles/L2356_doubled_threshold_fixed_core

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2356_doubled_threshold_fixed_core/_proof|_proof]]: A fixed normal core has a finite exact certificate covering all heights, arbitrary appended ones and doubled terminal valuations. Exact argument and scope.

***

**Significance.** Each accepted certificate removes an infinite family of
heights and trailing ones, not merely a finite word cutoff. The core
reference still grows with an unbounded mixed prefix.

**Dependency roles.** The proof derives the affine cylinder directly.
[[theory/g0_cycles/L2350_two_copy_mean_exchange/_index|L2350 supplies the doubled terminal threshold for a normal two-copy exchange]],
so it consumes this result when its negative prefix has a covered core.
That source consumer is separate from this elementary seed statement.

## Roadmap

The declared 245 core families are excluded. The unbounded single-two
position and arbitrary mixed cores remain open. [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/core_bound|The strengthened source-conditioned inequality]] locates the remaining cone without asserting events inside it.


**Standing.** Author-recorded, tier 0; no independent verification.

**How to verify.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/evidence/_index|The evidence contract]] states the exact finite coverage and its limitations.
