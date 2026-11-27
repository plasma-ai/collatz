---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/evidence
desc: |
  Reconstruct exact source bases, prefix filters, controls and finite height tests from the coefficient definitions.
tags: []
sources: []
created: 2026-10-27T12:00:00Z
updated: 2026-10-27T12:59:10Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/evidence/main.py
```

Expected runtime is several minutes. Python integers, Fraction and python-flint
check contacts, HNF/LLL transformations, source membership, indices, values,
and rational inequalities. Floating logarithms report sizes and diagnostic
comparisons; the proofs establish the asymptotic statements. No output or
private file is an input. The common source helpers are in the enclosing
integral_sources/evidence/util/ directory. Failure raises a nonzero exit,
including under python -O, using tools.Checker.

The default run reconstructs:

- All 24 phase bases h=2,...,7 and m=2,3,5,8, with both integral
  transitions against the full integer kernel, exact image determinant,
  cost and dyadic precision. Six positive finite realizers use h,m=(2,3)
  or (4,6), each for plus-three, minus-three and plus-five.
- Six fully paid four-phase prefix filters, m=3,4,6,10,18,34; the complete
  coefficient costs save more than 14,22,42,95,237,679 bits respectively
  for both returned rows. Source indices, inverse denominators, both
  operator norms and all polynomial witnesses are reconstructed.
- The rational-bank lacunary example at D=32,512, distinguishing rank
  one from rank two; the rational multiplier-five examples at D=16,24,32;
  the geometric, factorial and slow-gap formal controls, including four
  separate finite positive realizers of the slow-gap word.
- The exact cyclic roots for seeds 7,5,1 under plus-three, minus-three,
  plus-five at D=8,20,32, and the original seed-27 and 432 shear fixtures.
- The 102 selected actual source cuts from seeds 27 and 837799, 76 natural
  good reset rows including seed 7, and 216 weak-character rows, 84 beyond
  the unit-numerator guard. The finite selector uses depths at least 3,
  local length less than half the terminal reset clock, and D=4,8,12.
- Twenty-four original-prefix filter cases and nine phase-cut cases;
  ten full image-fiber cases at D=20,32,48,64,80 on the four-phase ramp
  and bounded integer-bank control; all source lifts and zero-image
  divisions are checked against the full integer source.
- Twenty-seven scalar [n/m] cases at h=1,2,4, n=12,20,28 and
  m=floor(3n/4),n,floor(5n/4), plus eighteen simultaneous cases at
  h=2,4, r=2,4,6 and n=hr-1,hr,(h+1)r. Each uses the documented
  finite k scan and an all-tail valuation bound.
- Every adjacent projected degree update from 8 through 80 for the
  four-phase ramp, through 64 for the persistent perturbation, and through
  48 for seed 27, with both combined changes and contact restrictions.

The --quick flag reduces the larger degree and scalar ranges and prints its
scope. Output JSON is disposable and written only to ignored output/.
The infinite statements of L3299-L3302 rest on their exposed proofs.
These calculations do not verify L527, global optimality, a cofinal height
law, or the realization of an infinite formal word by one integer.
