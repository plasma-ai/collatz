---
name: theory/models_computation/source_elimination/L5291_rational_shadow_integer_entry
title: "Finite integer entry of ternary rational shadows"
desc: "Positive reduced ternary rational shadows reach integers in finitely many steps, but integer entry alone loses a prescribed merger clock."
tags: []
sources: []
id: L5291
statement: "Every positive reduced rational m/3^k with k>0 follows its native E/O parity rule to a positive integer after exactly k O letters. The exponent drops by one at each O through the displayed numerator recurrence. Integer entry does not preserve a prescribed merger clock: the shadow 1/9 and the canonical endpoint 27 of rank 8 have opposite eventual two-cycle phases."
status: proved
tier: 0
depends_on: [L5281]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:35:09Z
---

# Finite integer entry of ternary rational shadows

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5291_rational_shadow_integer_entry/_proof|_proof]]: Positive reduced ternary rational shadows reach integers in finitely many steps, but integer entry alone loses a prescribed merger clock.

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
