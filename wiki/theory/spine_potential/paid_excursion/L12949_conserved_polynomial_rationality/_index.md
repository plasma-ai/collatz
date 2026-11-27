---
name: theory/spine_potential/paid_excursion/L12949_conserved_polynomial_rationality
title: "L12949: Summable conserved homogeneous polynomials force rationality"
desc: "Summable conserved homogeneous polynomials force rationality."
tags: []
sources: []
id: L12949
statement: |
  Let an infinite literal four-bit shortcut-3x+1 word have carries b_n,
  odd counts O_n, h_n=16^n b_n/3^O_(n+1), infinitely many nonzero h_n,
  and Gamma_n=m+sum_(i<n)h_i increasing to a finite Gamma>0. If, for one fixed
  d>=1, a symmetric real tensor c has sum_J |c_J| finite and
  sum_J c_J product_(l=1)^d Gamma_(n+j_l)=1 for every n>=0, then
  G(z)=sum_n 16^(-n)h_n z^n is rational. A free constant term and degrees
  increasing with n are excluded. No arithmetic upper supplier is asserted.
status: proved
tier: 0
lean: Collatz.L12949.claim
depends_on: [L11424, L6000]
created: 2026-10-30T00:00:00Z
updated: 2026-11-23T20:33:20Z
---

# L12949: Summable conserved homogeneous polynomials force rationality

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12949_conserved_polynomial_rationality/_proof|_proof]]: Summable conserved homogeneous polynomials force rationality.

***

**Standing.** The [complete author argument](_proof.md) has no independent review. The declaration named in the `lean:` field, `Collatz.L12949.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). Its proof factors the analytic series of the marginal weights through its finitely many zeros in a disc, and uses the finite alphabet of four-bit carries to turn the quadratically small recurrence error into an exact recurrence; it does not use the Lean proofs of the cited survivor claims. No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, so the card stays author-recorded (tier 0).

[[theory/spine_potential/paid_excursion/L11424_nonrational_normalized_survivor/_index|L11424 turns rationality into a contradiction on an ordinary positive survivor]].

[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds the carry product and supplies the finite positive Gamma limit]] in the survivor application.

## Verification

[[research/spine_potential/paid_excursion/overlapping_relations/compactness/evidence/_index|The exact finite evidence]] retains and reconstructs the original-source witnesses and controls. It does not decide an asymptotic supplier or independently verify the analytic proof.

## Roadmap

The stated result is closed at author scope; the source-dependent upper supplier remains open. [[research/spine_potential/paid_excursion/overlapping_relations/compactness/_index|The complete proof sketch and remaining arithmetic gap]] explain its use.
