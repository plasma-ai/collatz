---
name: theory/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/README
title: L576 independent verification harness
desc: Rerun instructions for the four independent L576 verifier legs -- finite_ground_truth.py, margin_splice.py, tail_interlocks.py, and w2s_surface.py, written from the frozen statement and definitions, importing neither author implementation; every verdict uses exact integers or Fractions, never floating point.
tags: []
sources: []
created: 2026-07-30T09:47:37Z
updated: 2026-09-05T00:54:50Z
---

# L576 independent verification harness

***

These four legs were written from the frozen statement and definitions. They do
not import or execute either author implementation (`uniform_check.py` or
`tail_closure.py`). Every decision uses Python integers or `fractions.Fraction`;
no harness verdict depends on floating-point arithmetic.

Run from the repository root with the system CPython 3 interpreter:

```sh
python3 collatz/theory/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/finite_ground_truth.py
python3 collatz/theory/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/margin_splice.py
python3 collatz/theory/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/tail_interlocks.py
python3 collatz/theory/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/w2s_surface.py
```

Each ordinary command prints `VERDICT=PASS` and exits 0 exactly when its stated
checks pass. Each leg has a mathematical negative control:

```sh
python3 collatz/theory/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/finite_ground_truth.py --control bad-conductor
python3 collatz/theory/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/margin_splice.py --control weaken-49
python3 collatz/theory/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/tail_interlocks.py --control exponent-133
python3 collatz/theory/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/w2s_surface.py --control wrong-sign
```

The four controls respectively replace `D_4` by `1`, replace the SZ constant
`49` by `40`, replace L328's denominator exponent `13.3` by `133`, and reverse
the W2S determinant sign. Thus they corrupt the mathematics rather than an
expected output string. Every control must print `VERDICT=FAIL` and exit 1.

The legs are structurally disjoint from the author's route:

- `finite_ground_truth.py` works directly with the defining prefix-sum
  numerator. It derives an `O(1)`-per-configuration update for the raw
  numerator, including the wrap seam, and exhausts all cyclic seam/sign
  configurations at `j = 3,...,8`. A global rotation merely translates both
  cyclic seam labels, so these are complete rotation-orbit representatives; the
  leg checks the exact rotation-unit identity at every cut, inventories all
  rotations explicitly at `j = 3`, and cross-checks its update against a
  literally rebuilt word for every configuration through `j = 6`. It never
  constructs a collapse, normalization, staircase case, or witness certificate.
- `margin_splice.py` treats the size bridge as exact rational inequalities. It
  compares the four first-monomial margins at a common 60th power, certifies
  every displayed integer witness, and checks both SZ threshold boundaries at
  each finite-table level.
- `tail_interlocks.py` reconstructs the L328 iterate with `Fraction`, checks the
  finite/branch/tail splice, and verifies the `a_j = 1` interlocks and top-pair
  bounds independently of the certificate census.
- `w2s_surface.py` evaluates W2S from the literal word recurrence and also reads
  the frozen commit to count semantically distinct implementations. Its source
  sweep is a reproducibility audit, not a premise of the mathematical identity.
