---
name: theory/models_computation/L10965_period_three_ancestor_boundary
title: "Period-three cores obstruct fixed finite inverse regularizers"
desc: "A complete 68-state product protects periodic cores; exact guarded searches delimit fixed-depth and adaptive ancestor tests."
tags: []
sources: []
id: "L10965"
statement: "There is a complete 68-state binary transformation product for which every period-at-most-three word is rigid. For every fixed finite set of unit inverse paths there are ordinary positive odd units n=(3^R*2^m-1)/7, with R>=2 even, m>=1 and m+R/2 divisible by 3, whose valid ancestors along those paths have editable-block density tending to zero as m grows, at every fixed width. An exhaustive all-positive-valuation search proves that the rational center -1/7 has no unit inverse path of multiplier less than one through depth 16; consequently such n with R>=17 and n>2*9^16 have no smaller ordinary unit ancestor through depth 16. Eight exact depth-(R+4) minimum-valuation tests for R=2,4,...,16 yield positive editable density and witness length overhead at most seven, without a uniform adaptive-depth theorem or a payer-maximality assertion."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T09:05:41Z
---

# Period-three cores obstruct fixed finite inverse regularizers

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10965_period_three_ancestor_boundary/_proof|_proof]]: A complete 68-state product protects periodic cores; exact guarded searches delimit fixed-depth and adaptive ancestor tests.

[[theory/models_computation/L10965_period_three_ancestor_boundary/evidence/_index|evidence/]]: Replay command, exact finite inputs, coverage and limitations.

***

**Standing.** Author-recorded, tier 0. No independent adversarial
review or formal verification is claimed. Finite computations have the
explicit scope below; they do not establish an unbounded density theorem.

**Context, not an imported premise.** [[theory/models_computation/L10964_periodic_family_ancestor_regularization/_index|Fixed-collar regularization]] explains why growing cancellation is the relevant boundary. [[theory/models_computation/L10963_neutral_edit_payer_obstruction/_index|The neutral-edit obstruction]] identifies the uniform-overhead input that these finite tests do not supply.

The [proof](_proof.md) states the argument and its limits. The
[evidence page](evidence/_index.md) gives the complete finite replay.

## Roadmap

The stated result is closed at author standing. A uniform length-overhead
bound for adaptive ancestors, the exact remaining input stated in the
[proof](_proof.md), remains open.
