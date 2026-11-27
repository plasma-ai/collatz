---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_minima
title: "Evidence for complete inverse minima"
desc: "Exact inverse recurrences, adaptive pruning, literal transport, complete fiber parents, native controls and finite-horizon witnesses."
tags: []
sources: []
created: 2026-10-27T03:40:00Z
updated: 2026-10-27T03:51:31Z
---

# Evidence for complete inverse minima

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_minima/main.py|main.py]]: ...

***

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_minima/main.py

Run the same command with `python -O` to exercise optimized execution.
Every obligation uses the shared Checker and remains active under optimization.
The entry point has no reduced mode and normally finishes within a minute
using Python integers, exact fractions and an explicit infinity marker.
It requires only the repository environment; all inputs are in the source.
Outputs are reproducible diagnostics under ignored `output/` and are not
evidence of a fresh successful run.

The checks cover the complete F recurrence against literal inverse DFS;
4500 adaptive-pruning grid pairs and 594 additional DFS comparisons;
300 one-doubling and 2100 transport comparisons; exact affine guards for
the separated-block family; all 55 smaller odd heads in the one-block
exclusion at167; the fixed-width witness at59273317; 996 stabilized odd
prefix comparisons; five large literal words without expanding their
large inverse trees; the two graph-root classifications; 4000 literal
first-return comparisons and 6001 odd-map identities; 469 complete
rank-grammar comparisons and 402 persistence checks; and native cycles.
The power-of-two horizon witnesses and valuation-recharge witnesses are
exact integers. Successful finite checks do not prove universal strict
improvement, the infinite graph-root statements, or the all-parameter
pruning theorem: those use the written proofs on L5268-L5275.
