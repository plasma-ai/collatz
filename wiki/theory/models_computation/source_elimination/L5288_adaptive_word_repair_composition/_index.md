---
name: theory/models_computation/source_elimination/L5288_adaptive_word_repair_composition
title: "Composing variable-run source repairs"
desc: "Exact input offsets compose through disjoint gadgets, including a native repair of two nonintegral candidates whose guarded family is already forward-paid."
tags: []
sources: []
id: L5288
statement: "Disjoint replacements of O E^a O^r EE by EO E^(a-1) O^r EO, for even a>=2 and integer r>=0, have an exact composable input-offset formula. Two individually nonintegral replacements can yield a positive native endpoint of rank less than R/4. The displayed all-reserve two-edit construction already has ordinary forward rank payment."
status: proved
tier: 0
depends_on: [L5281]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:35:09Z
---

# Composing variable-run source repairs

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5288_adaptive_word_repair_composition/_proof|_proof]]: Exact input offsets compose through disjoint gadgets, including a native repair of two nonintegral candidates whose guarded family is already forward-paid.

***

The [proof](_proof.md) is author-recorded, tier 0. The scope is the stated
arithmetic construction or obstruction; no universal source coverage follows.

**Dependency roles.** [[theory/models_computation/source_elimination/L5281_constant_fiber_rescheduling/_index|L5281 supplies the affine word decoder and native integrality]].

## Roadmap

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/arithmetic_repairs|arithmetic repair argument]]
states the consumer and the remaining prescribed-source gap.

## Evidence

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/arithmetic_repairs/main.py

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/arithmetic_repairs/_index|The evidence scope]]
distinguishes exact finite witnesses from the written all-parameter proofs.
