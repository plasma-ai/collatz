---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/evidence
title: Exact quotient and reciprocal controls
desc: |
  Checks low-degree rows, integral relative lifts, the primitive three-jet
  failure and its simultaneous repair, bounded reciprocal coefficients,
  literal order failures, and positive Schur pairs with excessive degree.
tags: []
sources: []
created: 2026-10-21T10:02:54Z
updated: 2026-10-21T10:02:54Z
---

# Exact quotient and reciprocal controls

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/evidence/main.py|main.py]]: ...

***

Author checks by Plasma AI, using integers, Python Fraction and exact
FLINT polynomial and matrix arithmetic. From the repository root run

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/evidence/main.py
```

The default full check takes a few seconds, uses one FLINT thread, and
writes no files. `--quick` reduces the row-bound grid to r<=64 and
the exhaustive binary grid to length six. Both modes retain all named
failure witnesses. Failure exits nonzero, including under Python -O.

The driver checks the normalized lower-degree rows and their height sum
for every permitted e and 9<=r<=256. It tests actual additional rows
and banded multiplication at r=9,17 on constant-zero, constant-one,
and the existing irregular source. Its small kernel calculations give
primitive rational generators, not certified saturated bases.

The relative-lift controls reconstruct the one- and two-jet families,
their nonintegral scalar quotients, exact integral lifts, functional
scaling, and rounding price. The higher-jet grid uses e=2,3,4,8 and
h=16,32,64,128, retaining exactly the fifteen pairs with e<r/8.
It checks the integral interpolation recurrence, whole scalar content,
isolated-coordinate quotient gauge, nonvanishing, and cheap repair.
In particular, e=3,h=32 has entire projected content `8*3^193`,
primitive gauge of 608 bits, and H_4 of 565 bits. These are chosen
module controls, not actual defective all-bounded spans.
The e=3 cases also check the residual-content bound and the exact
coefficient lower bound used in the unbounded cost failure; the
unbounded conclusion comes from the textual exponential comparison.

Every binary word of length one through nine is checked for the
reciprocal identity, coefficient bounds and prime-three denominators.
The literal words `010110010111` and `010110010111101000101101`
are the r=4 and r=8 normal order-failure witnesses. The one-event
r=19 word has its only one at index 28 and supplies a positive control.
The driver verifies exact normal determinants, centered clearing,
all order coefficients, Schur interpolation signs and reduced degrees,
and actual positive shortcut cylinders for these words and the r=71
three-jet control. A positive finite cylinder supplies no infinite
positive realizer or fixed-anchor forcing threshold.

The separate word `111000011` gives the r=3,s=5 normal control.
Its literal rational dual has a strictly positive image on all seven
numerator columns, excluding every nonzero coefficientwise nonnegative
numerator in that full order space. The driver checks the convolution
identity on each numerator monomial and the exact normal determinant.
This is a failure of an all-level positive-cone supplier, not an
unbounded-source or positive-evaluation obstruction.

The only external code dependencies are the repository's tools package,
FLINT, and the sibling `jet_selection/evidence/main.py` helper chain.
The latter uses `module_saturation/evidence/main.py` and
`root_division/evidence/main.py`. The irregular row control reads the
existing `weighted_forms/evidence/assets/normal_plane_obstruction.json`;
no private source, source PDF, discovery output or cached success is
needed. All new named witnesses are literal formulas or words in this
driver. The unbounded lifting and coefficient results are proved on
the owning pages; the finite checks prove no uniform escaping-height
bound, all-source interpolation theorem, or Collatz conclusion.
