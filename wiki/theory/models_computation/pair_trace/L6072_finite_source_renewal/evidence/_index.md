---
name: theory/models_computation/pair_trace/L6072_finite_source_renewal/evidence
desc: "Exact finite source counts, renewal pieces, cutoff comparisons and integer guard controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T17:08:37Z
---

# theory/models_computation/pair_trace/L6072_finite_source_renewal/evidence

[[theory/models_computation/pair_trace/L6072_finite_source_renewal/_index|..]]

[[theory/models_computation/pair_trace/L6072_finite_source_renewal/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6072_finite_source_renewal/evidence/main.py
```

Full and quick modes coincide. The check normally takes less than one
minute and 1 GiB. Dependencies are the repository environment, standard
library, and the retained quadratic-field implementation under
`L6071_one_count_occupation_contraction/evidence/util/` beside this claim.

The driver recomputes all 12,775 word/boundary pairs of lengths 0 through
8 and boundaries 0 through 24; canonical crossings for 1 through 1024;
the exact count-four near/wrap decomposition at boundaries 5 and 10;
three ceiling cutoffs; GE intervals and all four two-block integer
realizers; the unequal early-head cell; and finite realizations of the
Mersenne row obstruction. Required words and exact rational inputs are
literal mathematical fixtures in the implementation. Generated output
is disposable and written only under ignored `output/`.

Every obligation raises on failure even with optimization enabled.
Floats display values only. These finite checks support the named
formulas; the universal bounds and counterfamily proof are the prose
arguments, and the missing occupation bound is not checked or claimed.
