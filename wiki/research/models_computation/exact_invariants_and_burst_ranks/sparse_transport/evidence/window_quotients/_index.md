---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/window_quotients
title: "Exact affine quotient and past-residue evidence"
desc: "Rerunnable integer lattices, source replay, quotient distances, deflation and source-specific zero controls."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T21:37:56Z
---

# Exact affine quotient and past-residue evidence

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/window_quotients/main.py|main.py]]: ...

***

This entry point supports the author-recorded constructions L8079--L8081
and the finite cases in the adjacent selection and endpoint notes.
It imports no private scratch or cached success record.

Run from the repository root:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/window_quotients/main.py

The full and quick modes execute the same finite domain. Expected runtime
is a few minutes, depending on host load. Arithmetic decisions use integers
and exact Fractions with python-flint and the repository Checker. One
reported margin diagnostic is floating point; it decides no assertion.
All checks remain active under Python optimization.

Inputs are assets/published_values.json and the existing sibling
windows/assets complete-source, periodic-source and detector inputs.
The sibling arithmetic decoder replays all four complete original sources,
including companions and weights. The explicit norm-four control vector
is retained as an input and checked directly, independently of which
reduced basis a library happens to choose. Published finite bitlengths
are recomputed, not trusted as verdicts.

The domain includes 256 original-source kernel vectors; exact cylinder
counts at L=1,2,4,8,12,16,20,24 with brute comparisons through 12;
28 basic prescribed-residue cases including empty periodic fibers;
60 cases beyond zero reverse carries; 20 full saturated deflation
comparisons; 32 exact quotient distances with complete integer lifts;
and 12 native triple-deflation tests with two enlarged-alphabet
source-line controls. Helpers write only ignored output products.

The written proofs supply the general lattice and pigeonhole statements.
Finite evidence supplies no all-height coefficient bound, source-line
escape theorem or positive exit occupation estimate.
