---
name: theory/models_computation/source_elimination/L5502_uniform_palette_exception/evidence
desc: "Exact affine constants, native residue lifts and block counts for the palette obstruction."
tags: []
sources: []
created: 2026-10-27T17:35:00Z
updated: 2026-10-27T17:43:11Z
---

# theory/models_computation/source_elimination/L5502_uniform_palette_exception/evidence

[[theory/models_computation/source_elimination/L5502_uniform_palette_exception/_index|..]]

[[theory/models_computation/source_elimination/L5502_uniform_palette_exception/evidence/main.py|main.py]]: ...

***

From the repository root run:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L5502_uniform_palette_exception/evidence/main.py

The driver checks all three prefixes and every six-block continuation,
including unique native residues and the strict constant separation at
every intermediate letter. The infinite construction and dimension
deduction are proved in the owning proof, not extrapolated from this test.
It uses exact integers and rational arithmetic with the repository's shared
Checker, has no external inputs, and normally finishes within a few seconds.
