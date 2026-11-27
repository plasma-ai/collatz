---
name: theory/models_computation/L7724_sparse_deletion_finite_fibres
title: "Sparse deletion preserves a sparse automatic finite-fibre cut"
desc: "Let R be an irreflexive transitive synchronous relation on canonical least-significant-first positive binary words with right padding, containing every halted shortcut Collatz edge."
tags: []
sources: []
id: "L7724"
statement: "Let R be an irreflexive transitive synchronous relation on canonical least-significant-first positive binary words with right padding, containing every halted shortcut Collatz edge. If S is regular and |S intersect [1,X]| <= C X^alpha for X>=1, C>0 and 0<=alpha<1, put B=N_positive minus S. Then F_B={x in B: {y in B: x R y} is finite} is regular and also satisfies a power-saving counting bound. Consequently every finite iterated finite-fibre deletion is regular and sparse. If R is additionally well founded, its element-rank supremum is at least omega*2; no bound on the countable union of the finite peels is asserted."
status: "proved"
tier: 0
depends_on: ["L7600"]
created: "2026-10-28T00:40:00Z"
updated: 2026-10-28T00:48:33Z
---

# Sparse deletion preserves a sparse automatic finite-fibre cut

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7724_sparse_deletion_finite_fibres/_proof|_proof]]: Author-recorded argument with its exact domain, guards and limitations.

***

The [author proof](_proof.md) establishes the statement at tier 0.
No independent examination or formal verification is claimed.

**Dependency role.** [[theory/models_computation/L7600_expanding_periodic_local_order/_index|L7600 supplies expanding periodic parity cylinders with a prescribed low prefix]]; the needed elementary construction is restated in the proof.

**Evidence.** [[research/models_computation/automatic_order_compatibility/return_compatibility/evidence/_index|The shared exact replay]] checks the retained finite
witnesses and controls. It does not independently certify a general theorem.

## Roadmap

The stated result has no remaining proof obligation at author standing.
[[research/models_computation/automatic_order_compatibility/return_compatibility/_index|The all-input comparison construction]] remains open; this result
does not settle the Collatz conjecture.
