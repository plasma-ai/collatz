---
name: models_computation/L108_denominator_realization/evidence
desc: |
  Machine evidence for L108: admissible-set formula vs brute
  enumeration on two windows for every M <= 48, the rigidity grid,
  lattice purity/pump/orbit-set legs on four case lattices x six
  moduli, both floor-necessity witnesses, coverage-forcing sweeps
  to K = 12, and three mutation-falsifiability legs (sign-corrupted
  denominator, false period, dropped floor lift). Exact integer
  arithmetic; quick ~0.08 s, full ~0.1 s.
tags: []
sources: []
created: 2026-07-23T17:26:33Z
updated: 2026-07-23T17:26:33Z
---

# models_computation/L108_denominator_realization/evidence

[[models_computation/L108_denominator_realization/_index|..]]

[[models_computation/L108_denominator_realization/evidence/main.py|main.py]]:
Entry point: 14 checks across six legs (admissible set, rigidity, lattices,
floor witnesses, coverage forcing, mutation falsifiability); `--quick` caps the
modulus and K sweeps. Exit 0 iff all pass.

***

One entry point. main.py certifies the admissible-set formula, the
rigidity grid, the lattice batteries, both floor-necessity
witnesses, the coverage-forcing sweeps, and the mutation legs, in
quick and full modes, exact integer arithmetic throughout.
