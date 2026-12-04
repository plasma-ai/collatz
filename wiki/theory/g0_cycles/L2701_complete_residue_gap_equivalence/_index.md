---
name: theory/g0_cycles/L2701_complete_residue_gap_equivalence
desc: "Unbounded dyadic residue precision detects exactly nonintegral phase gaps and, with an exponent-one edge, exactly nonordinary sources."
tags: []
sources: []
id: L2701
statement: |
  For a positive rational d with odd reduced denominator, let r_b be
  its least nonnegative 2-adic residue modulo 2^b. There exists b>=1
  with r_b>d if and only if d is not an integer. For a closed positive
  rational unit 3x+1 source whose exponent word contains a one,
  some positive phase gap has such a residue certificate if and only
  if the source is not ordinary. In particular the equivalence holds
  for a word of length 2t and total 2a with a<2t.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:55:03Z
updated: 2026-10-27T21:55:03Z
---

# theory/g0_cycles/L2701_complete_residue_gap_equivalence

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2701_complete_residue_gap_equivalence/_proof|_proof]]: An explicit residue of a nonintegral gap and the exponent-one argument for source integrality.

***

The [proof](_proof.md) identifies what a complete residue refinement
decides. **Standing:** author-recorded, tier 0. It is not an independent
source-exclusion supplier: it detects the missing integrality premise.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|shared finite evidence]]
checks the explicit residue construction on the retained cut controls.

## Roadmap

The equivalence is closed. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/ordered_cuts|cut-selection sketch]]
keeps bounded explicit inequalities as its open supplier rather than
replacing it with this equivalent integrality test.
