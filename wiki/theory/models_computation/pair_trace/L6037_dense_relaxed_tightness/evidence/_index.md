---
name: theory/models_computation/pair_trace/L6037_dense_relaxed_tightness/evidence
desc: "A fresh finite first-hit sum, analytic tail and separate direct full-guard enumeration test the dense relaxed theorem without scratch data."
tags: []
sources: []
created: 2026-10-27T15:22:09Z
updated: 2026-10-27T15:22:09Z
---

# theory/models_computation/pair_trace/L6037_dense_relaxed_tightness/evidence

[[theory/models_computation/pair_trace/L6037_dense_relaxed_tightness/_index|..]]

[[theory/models_computation/pair_trace/L6037_dense_relaxed_tightness/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6037_dense_relaxed_tightness/evidence/main.py
```

Default and `--quick` run the same full check, normally under one
minute and below 1 GiB. The dependencies are Python's standard library
and the repository `tools` package. All mathematical comparisons use
integers and fractions; checks remain active under `-O`. No generated
JSON or prior success output is an input.

`util/boundary.py` resolves every odd positive $m\leq10000$ against
the minus-map cycle $5,7,10$. It checks every resolved first-hit weight,
recomputes the two exact side sums and adds the written analytic tail.
An unclosed path exceeding the explicit time brake fails. The helper
also checks the full exposed affine formula and Haar slope on twelve
nonzero boundaries in each residue class, all first-odd guards for
$i<12,u<9$, and the literal finite binary lifts for $1\leq j\leq12$.

`util/direct_guards.py` shares no first-hit decomposition code. It
enumerates all incoming words of lengths zero through sixteen at
original times zero through twelve, solves each whole ternary guard
in the original variable $u$, and computes the exact union of minimal
cylinders. It verifies the absence of pre-exposure side gains in this
finite window. This is a different author check, not an independent
verification tier. Its two union measures are lower bounds on the
infinite event. The infinite upper bound needs the proof's first-hit,
prefix-free-flow and analytic-tail arguments.

No test couples the infinite ternary sample to a fixed positive
integer with the prescribed binary word. The finite positive lifts
have growing original sources; the scope restriction is essential.
