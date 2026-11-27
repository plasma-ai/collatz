---
name: theory/spine_potential/paid_excursion/L11397_uniform_binary_target_price
title: "L11397: Uniform cheap binary target clearing is false"
desc: "A fully admitted changed cyclic target requires a 1576-bit clearing factor, despite a full-rank overlapping bank."
tags: []
sources: []
id: L11397
statement: |
  For every h>=1 and every positive ordinary source v_0 admitting
  8v_(s+1)=9v_s+e_s with binary e_s through N=3h+1 steps,
  if A=(e_(i+j+1))_(i<h,j<2h) has full row rank and
  y=(e_(2h+1+i))_(i<h), there exist an integer C>0 and
  b in Z^(2h) such that Ab=-Cy and C<=(512/81)^h.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T10:45:49Z
---

# L11397: Uniform cheap binary target clearing is false

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11397_uniform_binary_target_price/_refutation|_refutation]]: A fully admitted changed cyclic target requires a 1576-bit clearing factor, despite a full-rank overlapping bank.

***

The [refutation](_refutation.md) retains a completely specified h=512
word, its least positive admitted source, and the target's exact minimum
clearing factor. This also refutes uniform weighted-cost and G^2/C
bounds at that threshold, since both costs are at least C.

The assertion is finite and uniform. Its failure does not refute
[[theory/spine_potential/paid_excursion/L11399_native_weighted_hankel_lifting/_index|an unbounded-subsequence bound on one fixed infinite source]].

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/_index|exact local evidence]] generates the binary period and rational cyclic inverse,
checks the integer convolution, verifies minimal clearing, and replays
all literal native guards and endpoints. The refutation is author-recorded,
tier 0; no independent review is claimed.

## Roadmap

The stated uniform bound is false. Target-specific choices and fixed-source
subsequences remain distinct open quantitative questions.
