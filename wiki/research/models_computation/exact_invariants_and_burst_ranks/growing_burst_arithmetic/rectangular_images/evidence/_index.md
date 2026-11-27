---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/evidence
title: "Exact evidence for rectangular native affine images"
desc: "Recomputes finite determinant, kernel, native-prime, image-lattice and conductor witnesses with exact arithmetic."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T22:34:01Z
---

# Exact evidence for rectangular native affine images

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/evidence/main.py|main.py]]: ...

***

This is author evidence for the
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/_index|rectangular-image sketch]]
and finite tests accompanying L8178--L8180. It awards no independent tier
and does not prove an infinite source estimate by enumeration.

Run from the repository root in the prepared Python environment:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/evidence/main.py
```

The default run performs the full domain. It uses Python integers and
fractions, python-flint, NumPy and SciPy already declared by the project.
FLINT runs with one thread. Allow about three minutes and at most 3 GiB;
the polynomial inverse and order-1500 integer determinants dominate.
No network, Lean build, private input path or cached result is needed.
Every failed obligation returns nonzero even with optimized Python.

The checked domains are:

- Five exact algebra panels: 364 tail and paired-factorization tests,
  51 finite zero-run recurrence cases, 358 nonzero-polynomial native
  control rows with source-zero cases retained separately, and 34 binary
  plus 14 weighted full-kernel tests. Native controls include positive
  3x-1 cycles through 5 and 17 and 5x+1 cycles through 13 and 17.
- Every binary increment word at orders n=2,...,5 and every 1<=t<n:
  2504 cases, including 1712 nonzero determinant cases and 446
  rank-deficient-image cases. The implication is checked, not assumed.
- The [retained balanced word](assets/balanced_word.json) at orders
  2,3,6,12,40,320 and 1500,
  with exact rational factorization checks at the small orders and an
  exact primitive gain bound above 3526 at order 1500.
- Binary, one-defect and Thue--Morse words at n=62 and seven aspects,
  retaining every selected kernel vector, terminal-unit predicate,
  source certificate and complete primitive height.
- Six conductor families at n=32 and t=8,16,24: binary and geometric
  words realized with all guards, actual 27, actual 17*2^{40}-1,
  the positive 3x-1 cycle through 17, and the positive 5x+1 cycle
  through 13. Full kernel dimension, affine image rank, primitive
  valuation, positive quadratic and exact integer image reduction are
  checked. The V=7,C=64 congruence control checks the zero-direction
  obstruction separately.
- The literal 10007-bit period in [defect_period.json](assets/defect_period.json),
  with the bit at position 30021 flipped. The checker recomputes the
  rational inverse modulo z^10007-1 and its full common denominator,
  checks the integer coefficient-budget obstruction, constructs both
  affine directions and verifies their repaired gains by integer
  inequalities. It then realizes the same tape at a positive source
  and checks all 60044 intermediate native burst guards.

Both retained binary fixtures were obtained by a seeded pseudorandom
choice; their literal bits, not a discovery transcript, are the inputs.
The balanced fixture also has every native conductor checked at its
finite positive realizer. Small seeded domains are generated deterministically by the
retained helper. Decimal logarithms in ignored `output/results.json`
are diagnostic only. The decisive large gain comparisons use integers.
All output is disposable and is never used as an input to verification.
The universal implications are proved on the claim pages; no sampling
assertion is substituted for their hypotheses or their open height gap.
