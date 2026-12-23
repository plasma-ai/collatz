---
name: theory/models_computation/L14477_class_transposition_generator_bounds/evidence
desc: |
  Exact unit group, residue cover and small argument checks
  for the odd component in the fourteen-generator reduction.
tags: []
sources: []
created: 2026-12-23T04:45:48Z
updated: 2026-12-23T04:56:43Z
---

# theory/models_computation/L14477_class_transposition_generator_bounds/evidence

[[theory/models_computation/L14477_class_transposition_generator_bounds/_index|..]]

[[theory/models_computation/L14477_class_transposition_generator_bounds/evidence/main.py|main.py]]: ...

***

Run from the repository root.

```sh
uv run --no-sync python wiki/theory/models_computation/L14477_class_transposition_generator_bounds/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/L14477_class_transposition_generator_bounds/evidence/main.py --quick
```

Both modes take about a second or less and run all 77
checks using exact integers. The letters in the certificate
follow [the proof](../_proof.md). For each of 71 classes the
program substitutes the affine maps and excludes simultaneous
failure modulo 113 and 163. It also checks the partition
modulo 18375, generates three unit groups and searches the
odd graph up to $2^{17}$ to reach every odd integer through
2598 from one. The infinite induction, the machine simulation
and the separate two-prime table are proved on paper.
