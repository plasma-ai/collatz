---
name: theory/models_computation/annular_gluing/L5720_exact_source_cells
title: "Exact source cells and one-block residue extension"
desc: "Exact integer realization of a finite valuation word by horizon cells, rank-failure intervals and one residue class; extension retains the actual source digit."
tags: []
sources: []
id: L5720
statement: "For a positive finite valuation word of the literal 3n+1 shortcut and an integer source interval, impose positivity of every affine endpoint. Partition at all source-dependent c=16 horizon transitions through the largest possible shifted candidate time. On every complete cell the failing P16 source set is exactly an initial integer interval intersected with the full-word residue modulo 2^(A+1), as defined below. The residue extends by the one-block digit formula below, and the positive-integer child member sets partition the parent member set. In an occupied annulus [2^k,2^(k+1)), once A>=k the least residue is the source and every later actual lift digit is zero."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:49:39Z
updated: 2026-10-27T09:49:39Z
---

# Exact source cells and one-block residue extension

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5720_exact_source_cells/_proof|_proof]]: Algebraic proof of the residue lift, horizon partition, monotone rank cuts and fixed-source zero-digit property.

[[theory/models_computation/annular_gluing/L5720_exact_source_cells/evidence/_index|evidence/]]: Deterministic exact evidence for L5720, with explicit finite coverage and no private inputs.

***

The [proof](_proof.md) gives the exact state, all source-dependent horizon
cuts, the rank inequalities, and the extension rule. Incomplete cells are
kept explicitly. The result constructs a finite decision procedure for a
specified word and interval; it does not assert that every failing cell is
empty.

**Standing.** Author-recorded proof, tier 0. No independent or formal
verification is claimed. The finite checks include the unoccupied
[[theory/models_computation/annular_gluing/L5013_periodic_height_coverage/_index|L5013 cylinder]],
the occupied cylinders through 16408062403 and 10383226991, and native
cycles of both control maps. The latter must remain occupied.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5720_exact_source_cells/evidence/main.py
```

The [evidence specification](evidence/_index.md) distinguishes the finite
calibration from the general algebraic proof.

## Roadmap

The exact construction is complete. Uniform emptiness of all complete
failing cells is the open link in the
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/_index|source-height argument]].
It is equivalent to integer P16 in these coordinates, and supplies no
proved strict weakening of Collatz.
