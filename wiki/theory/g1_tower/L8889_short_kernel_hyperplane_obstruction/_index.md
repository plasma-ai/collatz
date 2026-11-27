---
name: theory/g1_tower/L8889_short_kernel_hyperplane_obstruction
title: "Short kernel vectors can miss an expensive constant direction"
desc: "A nonnegative unit-pivot matrix has arbitrarily many unit kernel vectors while every vector outside one coordinate hyperplane costs exponentially more."
tags: []
sources: []
id: L8889
statement: |
  For any integers r>=1 and k>=1, the integer matrix whose r equations
  are a_i+2a_(i-1)=0 for i=1,...,r, with k additional free coordinates,
  has entries in {0,1,2}, is surjective onto Z^r, and has an integral
  solution with a_0=1. Its kernel contains k independent unit vectors,
  but every kernel vector with a_0 nonzero has coefficient height at
  least 2^r. Thus generic short-vector counting, integral solvability
  of the prescribed coordinate, and unit image pivots do not imply a
  short vector outside a_0=0.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:39:35Z
updated: 2026-10-28T02:52:42Z
---

# Short kernel vectors can miss an expensive constant direction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8889_short_kernel_hyperplane_obstruction/_proof|_proof]]: A nonnegative unit-pivot matrix has arbitrarily many unit kernel vectors while every vector outside one coordinate hyperplane costs exponentially more.

***

This is a countermodel to a generic lattice inference, not to the
specific complete-word contact matrix in [[theory/g1_tower/L8888_tm_nonzero_constant_relation/_index|L8888]].

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean proof is claimed. The [proof](_proof.md) contains the full argument.

The [[research/spine_potential/g1_tower_kill_l527/branching_specialization/_index|branching specialization sketch]] explains the
role of this statement and the gaps separating it from L527. The
[[research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/_index|portable evidence]] replays finite tests;
it does not prove an infinite assertion.

## How to verify

Read the argument and its stated scope. From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/main.py
```

## Roadmap

The stated proposition has no remaining proof gap at its recorded
standing. Its limitations and the remaining whole-target obligations are
explicit in the linked research sketch.
