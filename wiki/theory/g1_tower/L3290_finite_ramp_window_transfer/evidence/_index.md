---
name: theory/g1_tower/L3290_finite_ramp_window_transfer/evidence
desc: |
  Rebuilt canonical pencils, all finite Hasse bounds, cylinder perturbations,
  actual integer reset prefixes and original-seed pullbacks with controls.
tags: []
sources: []
created: 2026-10-26T21:45:00Z
updated: 2026-10-26T21:48:13Z
---

# theory/g1_tower/L3290_finite_ramp_window_transfer/evidence

[[theory/g1_tower/L3290_finite_ramp_window_transfer/_index|..]]

[[theory/g1_tower/L3290_finite_ramp_window_transfer/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g1_tower/L3290_finite_ramp_window_transfer/evidence/main.py
```

The [driver](main.py) uses installed python-flint, exact integer and
rational arithmetic, and the shared Checker. It rebuilds the primitive
pencils through L3335's evidence helper, then checks the new assertions.
The declared domain is n=3,6,9,12 and d=1,2,5 for a=3, eta=1, plus
n=6,d=2 at a=5,eta=1 and a=3,eta=-1. Every Hasse derivative is
checked, as are five perturbations at the proved stability radius and
three at the finite-reset precision.

For the multiplier-three cases it constructs a positive integer bank
and executes all 5n resets, checking exact valuations, positive odd
endpoints, and the nonzero polynomial value. For the plus map it
constructs an eight-step actual prefix ending at that bank, retaining
both parity branches, and checks the integer polynomial pullback and
its full coefficient-norm bound. The finite realizer varies between
cases and is never treated as an infinite integer realization.

The Thue test checks starting indices 0 through 511. Cyclic controls
include the plus-map fixed bank, the minus-map 5,7,10 cycle and the
multiplier-five 1,3,8,4,2 cycle. The separate seed-seven determinant
keeps its exact root. All failures exit nonzero even under Python -O.
The full run takes a few seconds and reads no external input.

Two further pencils insert one extra depth at reset 2n, for n=9,12.
Their complete primitive contents and values are rebuilt from the
perturbed recurrence and its compatible seed. They check the stated
failure of literal periodic-content transfer with an internal defect.
The sparse-error repair checks the explicit windows after defects
64^m for 1<=m<=6, independently sums the first two prefix clocks,
and verifies the exact positive rate certificate 23/2250.

Selected finite values are:

| n | d | primitive V | primitive norm bits | proved bank precision | 5n-reset precision |
| --- | --- | --- | --- | --- | --- |
| 3 | 1 | 66 | 46 | 44 | 76 |
| 6 | 1 | 411 | 314 | 157 | 226 |
| 6 | 5 | 735 | 656 | 261 | 346 |
| 9 | 1 | 1224 | 963 | 333 | 451 |
| 12 | 5 | 4062 | 3596 | 796 | 991 |

The all-order warrant is the [proof](../_proof.md), including its
rectangular minor bound, convexity argument and uniform error terms.
These finite computations do not establish a window-selection theorem
for H1 or independently verify L3335.
