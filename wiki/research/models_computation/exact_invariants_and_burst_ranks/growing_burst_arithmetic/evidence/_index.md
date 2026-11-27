---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/evidence
desc: "Exact integer and rational checks of burst products, relation lattices, conductors, repetitions and native controls."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T16:31:59Z
---

# research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/evidence

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/evidence/main.py|main.py]]: ...

***

Exact integer and rational checks of burst products, relation lattices, conductors, repetitions and native controls.


## Run and coverage

From the repository root, using the prepared Python environment:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/evidence/main.py
```

The deterministic full check takes about one second; no reduced mode,
network access or extra packages are needed. It uses the shared Checker
and raises explicit errors on failed arithmetic obligations, including under
Python optimization. It writes no success cache or required output.

`util/product_checks.py` checks adjacent identities, arbitrary positive
partitions, full-group floors, full original/companion conductors, finite
completion identities at their native affine constants, two-prime products,
ternary-reserve examples and the finite large-gap panel. Integer threshold
comparisons determine applicability; floating logarithms only describe size.

`util/lattice_checks.py` checks nesting, maximal minors, full row-index
formulas, short-tail saturation, recovery of integral relations, unimodular
changes with identical form values, guarded nonconstant tapes, the formal
flag's failed conductor, the two independent small-Q points, word repetition
charges and the four positive native control cycles. Every required fixture
is read unconditionally. These finite checks do not prove universal
bounds or any infinite divergence claim.

`assets/original_source.json` retains the positive integer, with parameters
J=4096 and lift=1, used for the long example. It is a burst-transport original
fixture, reproduced here as exact input. Its provenance is the original-source
construction in the sparse-transport phase study; all conclusions used here
are recomputed from the retained integer. The executable advances exactly
86 literal steps, follows 1668 complete bursts, checks A=7436, and computes
products and the full relation index. No private path or historical version
is needed. Random panels use fixed seeds 8170 and 8171 and are not probability
estimates. The whole entry point is author evidence, not independent review.
