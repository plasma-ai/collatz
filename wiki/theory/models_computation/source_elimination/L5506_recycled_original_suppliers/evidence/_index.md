---
name: theory/models_computation/source_elimination/L5506_recycled_original_suppliers/evidence
desc: "Exact original lifts, defect-head compilation, high-growth mergers and positive control cycles."
tags: []
sources: []
created: 2026-10-27T20:30:00Z
updated: 2026-10-27T20:38:33Z
---

# theory/models_computation/source_elimination/L5506_recycled_original_suppliers/evidence

[[theory/models_computation/source_elimination/L5506_recycled_original_suppliers/_index|..]]

[[theory/models_computation/source_elimination/L5506_recycled_original_suppliers/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L5506_recycled_original_suppliers/evidence/main.py

The deterministic driver constructs120 complete original labels: three
companion formulas, five r values24,25,48,80,160, four exact precision
levels per formula, and two CRT lifts each. The denominator17 levels
are51,52,64,96; the denominator217 levels are75,76,96,160. Each path
checks positive native parity, every source rank, the unchanged threshold,
all comparison clocks and the signed occupation boundary. It also checks
the fixed-original horizon inequality used in L5507 on the latter40 cases.

The head compiler is checked on28,413 applicable states in the grid
C in {5,7,10}, k=0,...,40, b=0,1,2 and q=1,...,100. These finite
checks supplement the proof's modular construction. Auxiliary checks
reconstruct21 members of L5501's unbounded-growth family and the literal
high-growth witness n=100003559; they support the research distinction
between value and canonical rank, not an all-source frequency claim.
All four complete control cycles are checked. No saved success output
or external input is read. Checker stays active under optimized Python;
runtime is a few seconds.
