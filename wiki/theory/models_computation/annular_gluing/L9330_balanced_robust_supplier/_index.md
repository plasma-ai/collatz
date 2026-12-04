---
name: theory/models_computation/annular_gluing/L9330_balanced_robust_supplier
title: "A robust comparison at every balanced window"
desc: "An exact balanced 48-digit word excludes every robust comparison at three-quarter degree, while a sign row still pays."
tags: []
sources: []
id: "L9330"
statement: "For P=2187,Q=2048 and every even N>=2, every binary word whose reduced comparison degrees are (N/2,N/2) has a nonzero integer comparison (A,B) of pair degree at most floor(3N/4) satisfying |B(Q/P)|>(sum|b_j|)(Q/P)^N."
status: "refuted"
tier: 0
depends_on: ["L9318", "L9322"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:49:55Z
---

# A robust comparison at every balanced window

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9330_balanced_robust_supplier/_refutation|_refutation]]: Exact argument, dependency roles, controls and limits of the stated result.

***

For P=2187,Q=2048 and every even N>=2, every binary word whose reduced comparison degrees are (N/2,N/2) has a nonzero integer comparison (A,B) of pair degree at most floor(3N/4) satisfying |B(Q/P)|>(sum|b_j|)(Q/P)^N.

## Scope and verification

The [refutation](_refutation.md) is author-recorded, tier 0.
No independent review or Lean warrant is claimed. The
[[research/models_computation/annular_gluing/coupled_payment/original_bank/balanced_comparisons/evidence/_index|exact witness checks]] preserve their finite scope;
they do not establish a uniform comparison-cost bound or Collatz termination.

## Roadmap

The stated proposition is refuted by the retained finite witness.
[[research/models_computation/annular_gluing/coupled_payment/original_bank/balanced_comparisons/_index|The cofinal comparison supplier and whole-bank sketch]]
remain open at the gaps stated there.
