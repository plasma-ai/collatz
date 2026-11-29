---
name: theory/spine_potential/paid_excursion/L12945_bounded_analytic_cost_consumer
title: "L12945: Bounded analytic source cost forces rationality"
desc: "Bounded analytic source cost forces rationality."
tags: []
sources: []
id: L12945
statement: |
  Assume one fixed positive integer source m has sigma(m)=infinity. Fix r>1/16.
  For finite integer c with sum_j c_j 3^O_j g_(i+j)=0 for i<h and nonzero
  actual source S=sum_j c_j X_j, put B_r(c)=sum_j |c_j|3^O_j r^j/|S|.
  If such relations at unbounded h have B_r(c) bounded by one finite constant,
  then sum g_n z^n is rational, contrary to survivor nonrationality. Therefore
  the infimum of B_r over all finite widths tends to infinity on any
  hypothetical positive coefficient survivor. No upper supplier is asserted.
status: proved
tier: 0
lean: Collatz.L12945.claim
depends_on: [L11424]
created: 2026-10-29T00:00:00Z
updated: 2026-11-25T01:24:40Z
---

# L12945: Bounded analytic source cost forces rationality

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12945_bounded_analytic_cost_consumer/_proof|_proof]]: Bounded analytic source cost forces rationality.

***

**Standing.** The [complete author argument](_proof.md) is recorded at tier 0. The declaration named in the `lean:` field, `Collatz.L12945.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). Its proof imports the Lean modules of L11424 and uses its nonrationality theorem for the divergence clause. Its limit step is Tychonoff compactness with dominated convergence, and its analytic step factors the limit series by Mathlib's zero extraction, inverts the zero-free factor with a Taylor decay bound, and descends the resulting recurrence from the complex numbers to the rationals. No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, so the card stays author-recorded (tier 0).

[[theory/spine_potential/paid_excursion/L11424_nonrational_normalized_survivor/_index|L11424]] contradicts rationality obtained from the analytic limit.

## Verification

The [[research/spine_potential/paid_excursion/overlapping_relations/evidence/_index|complete finite checks and retained witnesses]] reconstruct the arithmetic examples. They neither prove an asymptotic supplier nor confer an independent tier.

## Roadmap

The stated result is closed at author scope. The source-dependent asymptotic supplier remains open in the linked research argument. The [[research/spine_potential/paid_excursion/overlapping_relations/_index|full proof sketch, controls and exact remaining gap]] explain the role of this claim.
