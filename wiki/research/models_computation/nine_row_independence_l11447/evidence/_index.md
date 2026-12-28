---
name: research/models_computation/nine_row_independence_l11447/evidence
desc: "Stage M numerical certificate for the reported nine-row independence bound: kernel, trigonometric majorant, Fourier estimates, residual direct averages and an independent audit. Exit 0 means those checks passed. Runtime about half a minute."
tags: []
sources: []
created: 2026-12-28T06:12:29Z
updated: 2026-12-28T06:12:29Z
---

# research/models_computation/nine_row_independence_l11447/evidence

[[research/models_computation/nine_row_independence_l11447/_index|..]]

[[research/models_computation/nine_row_independence_l11447/evidence/main.py|main.py]]: ...

***

The Stage M numerical certificate for
[[research/models_computation/nine_row_independence_l11447/_index|the reported nine-row result]].
The default run is the full check. `--quick` skips the independent
audit. Expected runtime is about half a minute.

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/nine_row_independence_l11447/evidence/main.py
```

The entry point copies the declared programs and inputs into a
temporary directory, rebuilds the cost kernel and transforms, checks
the polynomial majorant, enumerates the orders, tests the residual
numerators, and, in the full run, repeats the counts with the
independent audit. Arithmetic in the trusted path is integer and
rational. A floating-point transform in the audit is a diagnostic
only.

Checked clauses, in the full run:

- the rebuilt kernel tail peaks match the Stage M values and stay
  below the declared tail bound;
- the trigonometric majorant dominates the step cost on the grid,
  with the recorded curvature allowance;
- the four rotation laws produce the declared order counts, fallback
  counts and spectral peaks;
- every residual direct mean stays below $7/9$, with zero failures
  and the declared test counts;
- the independent audit reproduces the same order, polynomial,
  direct-gap and peak counts.

The check does not verify the field-lifting, return or window
reductions in stages C–L, and it does not prove L11447. Those
earlier programs and inputs are retained under `util/` and
`assets/` so a reader can rerun them. Several earlier audits read
freshly generated run output rather than a stored success log; a
reader who reruns those stages writes that output in a working
directory, not into the repository.

Inputs: `assets/poly.txt` and the twenty-four weight files named
`w*.txt` and `r*.txt`. Helpers: `util/kernM.py`, `util/fourM.py`,
`util/polyM.py`, `util/boundM.py`, `util/directM.py`,
`util/auditM.py`, `util/means9.py` and `util/signK.py`.
