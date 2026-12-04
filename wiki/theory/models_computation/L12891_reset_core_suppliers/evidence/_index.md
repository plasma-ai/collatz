---
name: theory/models_computation/L12891_reset_core_suppliers/evidence
title: "Evidence for L12891"
desc: "Ten reset cores, every affine height, and native controls."
tags: []
sources: []
created: 2026-10-30T00:33:13Z
updated: 2026-10-30T00:40:51Z
---

# Evidence for L12891

[[theory/models_computation/L12891_reset_core_suppliers/_index|..]]

[[theory/models_computation/L12891_reset_core_suppliers/evidence/main.py|main.py]]: ...

***

The entry point checks the ten exact source/target tuples in
`assets/cores.json`: positive exponents, both counts, the reset numerator
identity, the endpoint reset, positivity for every source input x>=1,
and every target label against its recorded source charge. It also
reconstructs the printed joint-core height table and isolated-core peak.
The asset is the proof's explicit witness list, not a discovery log.

It reconstructs both signed native control cycles, both coefficient-five
cycles, terminal repetitions, the 1319 increase and 6005 decrease, and
the non-subunit rational calibration. The proof, rather than these
finite checks, supplies ordinary recovery and arbitrary cyclic repetition.
The calculation does not establish universal ordinary-source coverage.

Run from the repository root in the prepared project environment:

```sh
uv run --no-sync python wiki/theory/models_computation/L12891_reset_core_suppliers/evidence/main.py
```

The only dependencies are the project `tools` package and Python's
standard library. Arithmetic is integer and exact Fraction arithmetic;
the full check normally takes less than two seconds. The standard
`--quick` flag does not reduce this small domain. Failure produces a
nonzero exit, including under `python -O`. The check writes no artifacts.
It awards no independent tier and does not certify L526.
