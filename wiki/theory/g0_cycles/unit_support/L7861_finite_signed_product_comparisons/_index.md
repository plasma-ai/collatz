---
name: theory/g0_cycles/unit_support/L7861_finite_signed_product_comparisons
desc: |
  Exact finite reductions classify selected whole ratio groups and bounded-arity closures while preserving all sign and multiplier controls.
tags: []
sources: []
id: L7861
statement: |
  For the source equations defined in the proof, the complete source-ratio group intersections have (integer neighbor, eligible row) counts T1 (1,1), M5 (4,2), F13 (3,3), F17 (3,3), F1 (3,2), path7 (22,7), path35 (3,2), path65 (5,3).
  The rational division saturation of the four offset-47 normalized source ratios contains no positive integer neighbor ratio.
  The eligible triple/five-factor closures of the twenty-row paths from 55 and 95 and the seven-row path from 2375 have respectively 46,56,8 rows, preserve their original supports, and contain no directed cycle. The eight-row set admits no new eligible four-positive/three-negative product.
status: proved
tier: 0
depends_on: [L7856, L7857]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T12:24:17Z
---

# theory/g0_cycles/unit_support/L7861_finite_signed_product_comparisons

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7861_finite_signed_product_comparisons/_proof|_proof]]: Self-contained author proof, with explicit domain and limitations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not been independently reviewed.

The exact sources, arithmetic algorithms and finite domains are part of the [proof](_proof.md). “Complete group” means all integer exponents, obtained by intersecting a complete Pell enumeration with an exact valuation lattice. “Fixed point” is always relative to the explicitly stated operand arity.

## Roadmap

The enumeration reduction is [[theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_index|L7856]], and the accepted operation is [[theory/g0_cycles/unit_support/L7857_signed_ratio_completion/_index|L7857]]. These comparisons test the scope of [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/_index|the source-conditioned supplier]]; they do not infer a universal lower bound from observed counts.

The shared [[theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_index|integer-count construction]] owns the [exact evidence](../L7856_integer_neighbor_count/evidence/_index.md). Its finite tests do not replace the universal proof or imply cycle-forced growth.
