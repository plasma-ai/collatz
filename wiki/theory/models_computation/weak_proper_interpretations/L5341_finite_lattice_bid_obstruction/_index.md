---
name: theory/models_computation/weak_proper_interpretations/L5341_finite_lattice_bid_obstruction
desc: "No proper weak canonical value is a finite min/max combination of bounded-defect scalar values."
tags: []
sources: []
id: L5341
statement: |
  No finite min/max lattice expression in scalar binary-word values of bounded increment dependence, with optional fixed additive constants, is both uniformly proper in canonical binary length and weak under W(2m)>=W(m), W(2m+1)>=W(3m+2) for every m>=1. This includes topical digit dynamics with bounded normalized reachable spread and topical readout, and finite lattice combinations of such scalar values.
status: proved
tier: 0
lean: Collatz.L5341.claim
depends_on: ["L5340", "L5334"]
created: 2026-10-27T03:07:43Z
updated: 2026-11-22T20:45:43Z
---

# theory/models_computation/weak_proper_interpretations/L5341_finite_lattice_bid_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5341_finite_lattice_bid_obstruction/_proof|_proof]]: Author argument with exact hypotheses, positive-integer comparisons, and explicit scope.

***

## Meaning and dependencies

[[theory/models_computation/weak_proper_interpretations/L5340_zero_rate_bounded_word/_index|The zero-rate bounded-word theorem]] removes the possible zero-rate exception for finite lattice combinations. [[theory/models_computation/weak_proper_interpretations/L5334_integral_inverse_normal_periods/_index|Integral inverse periods]] provide the pump comparison. This is a certificate-format exclusion. It says nothing about arbitrary readouts on a compact state space or unbounded normalized mixed min/max dynamics.

## Standing and verification

Author-recorded, tier 0. The [proof](_proof.md) has no independent whole-statement examination. The declaration named in the `lean:` field, `Collatz.L5341.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, and the tier stays as recorded. No proof of orbit boundedness or refutation of it is claimed.

## Roadmap

The stated result has no remaining mathematical gap at author standing. The [[research/models_computation/weak_proper_interpretations/_index|weak proper value construction]] remains open.
