---
name: theory/spine_potential/paid_excursion/L11400_nine_eighths_interval_consequence
title: "L11400: An interval consequence of binary 9/8 exclusion"
desc: "Excluding positive binary 9/8 carry orbits forces fractional-part span at least 2/17 and excludes every eventual translated interval of width 1/8."
tags: []
sources: []
id: L11400
statement: |
  Assume there is no infinite positive integer recurrence
  8v_(n+1)=9v_n+e_n with e_n in {0,1}.
  Then every real xi>0 satisfies
  limsup_n {xi(9/8)^n}-liminf_n {xi(9/8)^n}>=2/17.
  Also, for every 0<=s<=7/8, the fractional parts of xi(9/8)^n
  are not eventually contained in [s,s+1/8).
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-11-26T21:53:56Z
---

# L11400: An interval consequence of binary 9/8 exclusion

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11400_nine_eighths_interval_consequence/_proof|_proof]]: Excluding positive binary 9/8 carry orbits forces fractional-part span at least 2/17 and excludes every eventual translated interval of width 1/8.

***

This is an author-recorded conditional theorem, tier 0. The [proof](_proof.md)
uses actual integer floors and one fixed shift to a positive original.
The [[research/spine_potential/paid_excursion/paid_ancestry/block_obligations|native block dictionary]] makes its hypothesis a necessary consequence of L529.
It proves no exclusion unconditionally, no converse to L529 and no
consequence for the classical 3/2 Z-number problem. No claim of priority or of
a strongest published bound is made.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/_index|exact local evidence]] checks 121 rational interval carry sets. The all-real
statement follows from the written interval argument, not the finite grid.
No independent review is asserted.

## Roadmap

The conditional deduction is complete at author standing. Its native
positive-integer exclusion premise remains open.
