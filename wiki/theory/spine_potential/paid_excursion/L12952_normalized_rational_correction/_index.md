---
name: theory/spine_potential/paid_excursion/L12952_normalized_rational_correction
title: "L12952: Actual-source rational corrections have no rounding charge"
desc: "Actual-source rational corrections have no rounding charge."
tags: []
sources: []
id: L12952
statement: |
  Let a rational vector v satisfy X dot v=1 and all original cleared carry
  rows A_i v=0 for i<h at a finite full width. For rational r>1/16 and
  W=diag(3^O_j r^j), project W^(-1) A_h^T onto the image under W of the
  source-zero old-row kernel, obtaining pi. If the new system is feasible,
  z=W^(-1)(-A_hv)pi/||pi||^2 is the minimum weighted Euclidean correction
  when A_hv!=0, and z=0 otherwise. Its full l1 charge is at most
  sqrt(K+1)|A_hv|/||pi||. Clearing denominators after normalization gives an
  integer relation with its actual nonzero source and full binary divisibility.
  A coherent chain with summable complete charges supplies L12947; no such
  asymptotic bound is asserted.
status: proved
tier: 0
depends_on: [L12945, L12948, L11424]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T02:29:55Z
---

# L12952: Actual-source rational corrections have no rounding charge

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12952_normalized_rational_correction/_proof|_proof]]: Actual-source rational corrections have no rounding charge.

***

The [complete author argument](_proof.md) is recorded at tier 0. It has no independent review or formal verification.

[[theory/spine_potential/paid_excursion/L12945_bounded_analytic_cost_consumer/_index|L12945 consumes the bounded analytic cost supplied by a summable chain]]; [[theory/spine_potential/paid_excursion/L12948_analytic_source_distance/_index|L12948 separates complete cost from an immediate residual lower bound]]; [[theory/spine_potential/paid_excursion/L11424_nonrational_normalized_survivor/_index|L11424 supplies finite constraint independence on a hypothetical survivor]].

## Verification

[[research/spine_potential/paid_excursion/overlapping_relations/compactness/evidence/_index|The exact finite evidence]] retains and reconstructs the original-source witnesses and controls. It does not decide an asymptotic supplier or independently verify the analytic proof.

## Roadmap

The stated result is closed at author scope; the source-dependent upper supplier remains open. [[research/spine_potential/paid_excursion/overlapping_relations/compactness/_index|The complete proof sketch and remaining arithmetic gap]] explain its use.
