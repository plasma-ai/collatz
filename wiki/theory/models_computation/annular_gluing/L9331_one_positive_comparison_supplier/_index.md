---
name: theory/models_computation/annular_gluing/L9331_one_positive_comparison_supplier
title: "One positive coefficient at every balanced window"
desc: "A balanced 192-digit antichain word excludes every one-positive-coefficient denominator; mixed-sign pairs still pay."
tags: []
sources: []
id: "L9331"
statement: "For every even N>=2 and binary word with reduced comparison degrees (N/2,N/2), its degree-floor(3N/4) integer comparison kernel contains a nonzero denominator with exactly one positive coefficient and all its other coefficients nonpositive."
status: "refuted"
tier: 0
depends_on: ["L9318", "L9326"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:49:55Z
---

# One positive coefficient at every balanced window

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9331_one_positive_comparison_supplier/_refutation|_refutation]]: Exact argument, dependency roles, controls and limits of the stated result.

***

For every even N>=2 and binary word with reduced comparison degrees (N/2,N/2), its degree-floor(3N/4) integer comparison kernel contains a nonzero denominator with exactly one positive coefficient and all its other coefficients nonpositive.

## Scope and verification

The [refutation](_refutation.md) is author-recorded, tier 0.
No independent review or Lean warrant is claimed. The
[[research/models_computation/annular_gluing/coupled_payment/original_bank/balanced_comparisons/evidence/_index|exact witness checks]] preserve their finite scope;
they do not establish a uniform comparison-cost bound or Collatz termination.

## Roadmap

The stated proposition is refuted by the retained finite witness.
[[research/models_computation/annular_gluing/coupled_payment/original_bank/balanced_comparisons/_index|The cofinal comparison supplier and whole-bank sketch]]
remain open at the gaps stated there.
