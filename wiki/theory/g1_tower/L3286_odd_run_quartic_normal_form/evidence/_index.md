---
name: theory/g1_tower/L3286_odd_run_quartic_normal_form/evidence
desc: |
  Exact Vandermonde indices, both lattice inclusions, quartic reductions,
  original-bank controls, and formal long-run windows.
tags: []
sources: []
created: 2026-10-26T17:00:00Z
updated: 2026-10-26T17:27:05Z
---

# theory/g1_tower/L3286_odd_run_quartic_normal_form/evidence

[[theory/g1_tower/L3286_odd_run_quartic_normal_form/_index|..]]

[[theory/g1_tower/L3286_odd_run_quartic_normal_form/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3286_odd_run_quartic_normal_form/evidence/main.py
```

The driver uses exact integer and rational arithmetic from python-flint
and the repository's Checker. It reconstructs each input and checks
the Vandermonde valuation, padding, Taylor constraints, and membership
of 2^D times every box basis vector. Exact Hermite and reduction
transformations retain their unimodularity certificates. The quartic
height bound is checked without floating-point arithmetic.
The positive quadratic alternative uses an exact Gauss-reduced
linear basis. Its determinant, reduction inequalities, actual lattice
membership, negative discriminant and shortest-length norm bound are
checked directly.

Both signs and multipliers three and five occur. Actual controls keep
the seed-seven bank, the 3x-1 fixed point, and a positive 5x+1 finite
run with its original large integer bank. The latter is not a divergent
orbit or an H1 realization. The three-phase and automatic formal
tapes are tested at six late odd runs each; their nested finite bank
residues are not asserted to be integer realizers. A rational center
-1/3 tests persistence without a nonnegative integer center.

The default check includes degrees one through seven in the elementary
matrix fixtures; `--quick` restricts those fixtures to degrees one
through four. All controls and formal quartic windows run in both
modes. Runtime is expected to be measured in seconds. These finite
checks do not prove cofinality or the persistent-factor theorem;
the proof gives those arguments directly. Returned reduced vectors
are not certified globally shortest.
