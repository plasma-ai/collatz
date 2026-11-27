---
name: research/models_computation/source_arithmetic_tools/rigidity/geometric_rows/evidence
title: "Exact geometric-row and sparse-lift evidence"
desc: "Rerunnable finite consumers, effective readings, circuit and gap checks, occupied binary cones, and full original-price controls."
tags: []
sources: []
created: 2026-10-29T22:02:00Z
updated: 2026-10-29T22:09:38Z
---

# Exact geometric-row and sparse-lift evidence

[[research/models_computation/source_arithmetic_tools/rigidity/geometric_rows/_index|..]]

[[research/models_computation/source_arithmetic_tools/rigidity/geometric_rows/evidence/main.py|main.py]]: ...

***

From the repository root run:

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/geometric_rows/evidence/main.py

The default runs every finite leg in several minutes using exact integers
and fractions, python-flint and z3-solver from the repository environment.
The shared Checker records failures explicitly, including under optimization.
`--quick` omits the selected cheap-row grid, the two recurrence censuses
and the bounded rational-source census; it is reduced coverage.

The [[research/models_computation/source_arithmetic_tools/rigidity/geometric_rows/_index|mathematical account]]
states the scopes and limitations. The universal propositions L11310-L11313
rest on their written proofs, not on these finite checks. No independent
verification or native infinite-source exclusion is claimed.

The native witness checks cover the binary scalar recurrence and listed
physical chart, with all their finite integer endpoints. They do not establish
admissible generation or occurrence on a hypothetical forbidden orbit.

## Inputs and checked obligations

- `assets/nonunit_reading.json` holds the flipped final binary digit and a
  saturated rank-three kernel basis. Its HNF, slope gcd, earlier source-1
  contacts and failed final endpoint are reconstructed.
- `assets/dense_direction.json` holds a 96-bit word and the useful integer
  rows. The full no-support-at-most-five certificate, rank 32, norm 26,
  support 24, geometric guards and complete native originals are recomputed.
- `assets/fractional_digits.json` holds the five exact rational digit
  witnesses. Bounds, digit and state contacts, positive source readings and
  the failure of integral endpoints after scaling are checked without a
  numerical root calculation. Complete binary bitsets independently enumerate
  all initial states for their specified polynomials.
- `assets/empty_cones.json` holds 100 polynomial inputs, not solver verdicts.
  Each nonzero binary cone is freshly tested for emptiness without its source
  inequality. This prevents attributing an empty-cone exclusion to native
  source arithmetic.
- `assets/coherent_rows.json` holds four finite prefix-preserving sequences
  and their found rows. All contacts and geometric guards are checked. These
  rows are upper certificates, not minimum-norm certificates.

The complete recurrence census enumerates all 9180 five-term polynomials of
degrees 4 through 18, and every nonzero binary 3d-prefix in each. It checks
the 18 occupied cones, 69 words, their full ranks and exact source readings.
The additional 8710 degree 19 through 26 cases are restricted to negative
evaluation at a native ratio. Each solver must conclude SAT or UNSAT;
unknown, timeout and an exhausted model cap fail the evidence.

The other legs replay the all-kernel GE_1 obstruction, its native GE_139
repair and full primitive pair; all 63 retained native rows and three k431
interleaved rows; the D=7 alphabet correction; selected cheap classes for
all binary words of lengths 3,6,9; inhabited q=2 common readings; 3752
nonzero sparse polynomial counterchecks with leading cancellations;
33 circuit checks; all nonzero binary convolution vectors at k<=5;
the full shifted original-price identity; signed points and exact 3x-1,
5x+1 cycles; and the bounded odd-denominator census stated on the owner.

The retained source inputs for the 63 rows and the interleaved word stay
with the [[research/models_computation/source_arithmetic_tools/rigidity/normal_windows/evidence/_index|normal-window owner]].
Shared kernel and full-pullback arithmetic is loaded from its tree paths.
No required input comes from a scratch directory or a cached success log.
Only disposable products are written to `output/`.
