---
name: theory/models_computation/L9501_gated_reader_cone_obstructions
title: "Exact cone obstructions after regular exit gates"
desc: "Five specified reader cones fail block payment, including finite lexicographic tuples and a two-block lookahead repair."
tags: []
sources: []
id: "L9501"
statement: "On the ordinary G relation and exit domains of L9500, none of the five feature cones specified here admits a finite lexicographic tuple of nonnegative real linear combinations strictly decreasing on every D_k to D_k edge. The cones are the 5192 sign-controlled row-substochastic affine-register features; the 174 and 750 sign-controlled binary-pattern features of lengths at most three and five with position degrees zero through two in both orientations; their 5942-column register/pattern union; and the 1500-column length-five pattern family with two-block sign context. The first four use k=1, the last k=2."
status: proved
tier: 0
depends_on: [L9500]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T17:09:44Z
---

# Exact cone obstructions after regular exit gates

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9501_gated_reader_cone_obstructions/_proof|_proof]]: Weighted literal edges separate five feature cones and force every coordinate of a proposed finite tuple to tie.

[[theory/models_computation/L9501_gated_reader_cone_obstructions/evidence/_index|evidence/]]: Integer replay of all feature columns, literal guards, native controls and unresolved branching-core pruning.

***

The [proof and feature definitions](_proof.md) specify each cone and its
positive weighted edge obstruction. Scalars are one-coordinate tuples. The
conclusion includes arbitrarily many finite lexicographic coordinates from
each specified cone, not arbitrary matrix or nonlinear comparisons.

**Dependency role.** [[theory/models_computation/L9500_guarded_signed_radix_product/_index|L9500 supplies the exact ordinary block relation and finite exit gates]].
The leading gate is constant on every edge in the appropriate dual.

**Standing.** Author-recorded, tier 0. All finite inequalities have solver-free
integer replay. No independent review or formal verification is claimed.
Neither GE_bin nor the Collatz conjecture is refuted.

## Roadmap

The five exclusions are closed at author standing. The
[[research/models_computation/base_six_costs/binary_block_interface|branching-reader and terminal-cone construction]]
remains open. The [evidence](evidence/_index.md) preserves unresolved finite
branching instances without assigning an infeasibility verdict.
