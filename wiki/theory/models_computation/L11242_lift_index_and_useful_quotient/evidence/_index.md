---
name: theory/models_computation/L11242_lift_index_and_useful_quotient/evidence
title: "Exact integer lift and quotient evidence"
desc: "Complete indices, full integer left inverses, two nontrivial-index witnesses, and seven useful quotient lifts with original prices."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T21:10:45Z
---

# Exact integer lift and quotient evidence

[[theory/models_computation/L11242_lift_index_and_useful_quotient/_index|..]]

[[theory/models_computation/L11242_lift_index_and_useful_quotient/evidence/main.py|main.py]]: ...

***

Run
`uv run --no-sync python wiki/theory/models_computation/L11242_lift_index_and_useful_quotient/evidence/main.py`.
Expected runtime is under two minutes, single-threaded. Python-flint
supplies exact integer Hermite/Smith forms and rational matrices.
The entry point uses `tools.Checker`; inner obligations raise explicit
exceptions, including under `python -O`. There is no quick mode.

The checks cover all 708 Hankel-invertible words at J=1,2,3 and six
retained words at J=4,8,12,16,24,32. `assets/words.json` keeps the
complete binary words and their recomputed determinant/index data.
They were selected by the deterministic seed 1124208, taking the first
guarded word at each listed J. Search replay is unnecessary: the
entry point checks the retained words themselves.

`assets/lift_witnesses.json` retains both index-two and index-three
witnesses, all relaxed coefficients, complete ordinary native endpoint
tuples, repaired quadratic and linear coefficients, and every primitive
original price. The entry point starts from the supplied relaxed rows
and recomputes these quantities; a new lattice reduction tie-break
cannot silently replace the stated witnesses.

For six primitive toric matrices it constructs integer left inverses
and checks equality of the resulting graph with the whole mixed
integer kernel. It then checks seven full quotient constructions,
including the nonprimitive index-three case: the source-zero lattice,
exact quotient Gram matrix, Gauss reduction, nearest-plane inequalities,
generation of the whole mixed lattice, fourteen useful original values
and their binary precisions. All fourteen values exceed their divisors.

These are finite author checks of the constructions in
[[theory/models_computation/L11242_lift_index_and_useful_quotient/_index|L11242]].
They assert no cofinal metric estimate, shortest monomial vector, fixed
infinite native original or independent verification tier. The helpers
load the adjacent L11240/L11241 implementations by repository path;
no private workspace or cached success output is required.
