---
name: theory/models_computation/pair_trace/L6039_variable_dense_relaxed_tightness/evidence
desc: "Exact predecessor closure, complete small-source pools and a separate direct full-guard screen support the variable dense relaxed theorem."
tags: []
sources: []
created: 2026-10-27T17:50:00Z
updated: 2026-10-27T17:59:44Z
---

# theory/models_computation/pair_trace/L6039_variable_dense_relaxed_tightness/evidence

[[theory/models_computation/pair_trace/L6039_variable_dense_relaxed_tightness/_index|..]]

[[theory/models_computation/pair_trace/L6039_variable_dense_relaxed_tightness/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6039_variable_dense_relaxed_tightness/evidence/main.py
```

Default and `--quick` run the same full finite checks, normally under
ten seconds and below 1 GiB. Dependencies are Python and the repository
`tools` package. Arithmetic is exact; every check remains active under
`-O`. No disposable output or private path is an input.

The required input `assets/small_boundary.json` is the 22-state
backward-closed certificate printed in the proof. It is an explicit
mathematical witness, not a cached success result. `main.py` recomputes
every possible predecessor, checks every excluded boundary seed, and
checks that the set omits the initial state. There is no word-length cap
in this reduction.

The program also completes the positive-source pools $1,\ldots,7$
and $1,\ldots,11$, checking attenuation of every encountered cycle,
and verifies the exact first fractional branches at three and seven.
A separate direct affine calculation screens 35 dense prefixes
from three blocks of lengths two or three against all 16383 incoming
words starting with one of lengths at most fourteen. It checks all
64854 strict-clock guard candidates at the fixed ternary coordinate
three. This finite screen is a lower-level consistency check, not the
infinite theorem. Exact residue sums are also checked for discrepancies
three through fifteen; the proof gives their general formula.

The infinite conclusion depends on the written discrepancy induction,
the probability-flow inequality and the common countable boundary union.
No finite test asserts an infinite positive-integer trajectory.
