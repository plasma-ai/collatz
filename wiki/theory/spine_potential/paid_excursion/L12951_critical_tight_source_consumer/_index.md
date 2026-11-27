---
name: theory/spine_potential/paid_excursion/L12951_critical_tight_source_consumer
title: "L12951: Critical tightness and polynomial Hilbert costs retain the source"
desc: "Critical tightness and polynomial Hilbert costs retain the source."
tags: []
sources: []
id: L12951
statement: |
  For one unchanged positive coefficient survivor, let finite integer carry
  relations at unbounded heights h have actual S=sum c_jX_j!=0 and critical
  coefficients beta_j=c_j lambda_(4j)/S. If these beta are uniformly bounded
  and tight in l1, they yield a nonzero conserved linear functional and
  contradict L12949 and L11424. A sufficient condition is a bounded moment
  sum |beta_j|w_j for a fixed proper weight w_j tending to infinity, or a
  bounded Hilbert cost sum(u_j beta_j)^2 for fixed positive u with
  sum u_j^(-2) finite. The choice u_j=j+1 suffices. Divergent sum u_j^(-2)
  does not furnish this general compactness mechanism: exact fixed-height
  costs can have infimum zero on a nonrational formal literal word.
status: proved
tier: 0
lean: Collatz.L12951.claim
depends_on: [L12949, L11424, L6000, L6001]
created: 2026-10-30T00:00:00Z
updated: 2026-11-23T20:33:20Z
---

# L12951: Critical tightness and polynomial Hilbert costs retain the source

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12951_critical_tight_source_consumer/_proof|_proof]]: Critical tightness and polynomial Hilbert costs retain the source.

***

The [complete author argument](_proof.md) is recorded at tier 0. The declaration named in the `lean:` field, `Collatz.L12951.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide); no `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, and the card has no independent review, so the tier stays as recorded.

[[theory/spine_potential/paid_excursion/L12949_conserved_polynomial_rationality/_index|L12949 supplies the conserved-functional rationality implication]]; [[theory/spine_potential/paid_excursion/L11424_nonrational_normalized_survivor/_index|L11424 excludes that rationality at an ordinary positive survivor]]; [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies the finite carry product and positive Gamma limit]]; [[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|L6001 identifies survivor distinctness]].

## Verification

[[research/spine_potential/paid_excursion/overlapping_relations/compactness/evidence/_index|The exact finite evidence]] retains and reconstructs the original-source witnesses and controls. It does not decide an asymptotic supplier or independently verify the analytic proof.

## Roadmap

The stated result is closed at author scope; the source-dependent upper supplier remains open. [[research/spine_potential/paid_excursion/overlapping_relations/compactness/_index|The complete proof sketch and remaining arithmetic gap]] explain its use.
