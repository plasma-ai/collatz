---
name: theory/models_computation/pair_trace/L6071_one_count_occupation_contraction/evidence
desc: "Exact quadratic-field probabilities and the all-length one-count counterexample."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:36:44Z
---

# theory/models_computation/pair_trace/L6071_one_count_occupation_contraction/evidence

[[theory/models_computation/pair_trace/L6071_one_count_occupation_contraction/_index|..]]

[[theory/models_computation/pair_trace/L6071_one_count_occupation_contraction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6071_one_count_occupation_contraction/evidence/main.py
```

Full and quick modes coincide; expected runtime is under a minute and
memory below 1 GiB. Dependencies are the standard library and the
repository Checker and evidence_parser. All theorem checks survive
optimized Python. Results are written only to ignored output/.

The field implementation represents a+b*sqrt(2) by two exact
fractions. Opposite-sign comparisons use a^2-2b^2 with the sign
of a, never floating-point approximation. It constructs normalized,
nonnegative distributions through count five and sums each infinite
gap law exactly over the order 2*3^(P-1). This is exact all-length
coverage, with no guessed inverse-depth cutoff. It also composes
155 independent chronological gap products for counts 1..3 with
each gap in 0..4, and checks their probabilities and omitted mass.

main.py checks the displayed probabilities at P=3,B=5 and the
strict squared inequality. The second witness B=10 is also checked.
Approximate ratios in the output are descriptive only. These are
counterexamples to the specified one-count assertion; neither a
cumulative bound nor all-start JOIN is refuted.
