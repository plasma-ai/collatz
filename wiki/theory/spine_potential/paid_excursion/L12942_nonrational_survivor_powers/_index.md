---
name: theory/spine_potential/paid_excursion/L12942_nonrational_survivor_powers
title: "L12942: All normalized survivor powers are nonrational"
desc: "All normalized survivor powers are nonrational."
tags: []
sources: []
id: L12942
statement: |
  For one positive coefficient survivor and every integer d>=1,
  sum_(n>=0) Y_n^d z^n is nonrational. In particular the matrices
  (Y_(i+j)^2)_(0<=i,j<=h) are nonsingular at unbounded heights h>=1.
  At those heights the actual quadratic transport has an integer relation
  of nonzero original value using only diagonal monomials X_j^2 with 0<=j<=h.
  No coefficient-height rate or sublinear width is asserted.
status: proved
tier: 0
depends_on: [L11424, L12940, L12941]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T23:49:59Z
---

# L12942: All normalized survivor powers are nonrational

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12942_nonrational_survivor_powers/_proof|_proof]]: All normalized survivor powers are nonrational.

***

The [complete author argument](_proof.md) is recorded at tier 0. It has no independent review or formal verification.

[[theory/spine_potential/paid_excursion/L11424_nonrational_normalized_survivor/_index|L11424]] excludes the derived linear recurrence for Y. [[theory/spine_potential/paid_excursion/L12940_actual_quadratic_transport/_index|L12940]] transports the diagonal quadratic direction with its full source cost. [[theory/spine_potential/paid_excursion/L12941_finite_pattern_differentiation/_index|L12941]] differentiates a hypothetical power recurrence.

## Verification

The [[research/spine_potential/paid_excursion/overlapping_relations/evidence/_index|complete finite checks and retained witnesses]] reconstruct the arithmetic examples. They neither prove an asymptotic supplier nor confer an independent tier.

## Roadmap

The stated result is closed at author scope. The source-dependent asymptotic supplier remains open in the linked research argument. The [[research/spine_potential/paid_excursion/overlapping_relations/_index|full proof sketch, controls and exact remaining gap]] explain the role of this claim.
