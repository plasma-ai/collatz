---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/root_division/evidence
title: Exact evidence for root division and the full bounded kernel
desc: |
  Direct integer and rational checks of joint division and its centered
  factors, finite failure controls, the explicit 129-vector basis,
  normal-index and nonvanishing certificates, and the prescribed-prefix
  height comparison. The unbounded closure hypothesis is not tested away.
tags: []
sources: []
created: 2026-10-21T04:33:31Z
updated: 2026-10-21T04:33:31Z
---

# Exact evidence for root division and the full bounded kernel

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/root_division/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/root_division/evidence/main.py|main.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/root_division/evidence/produce.py|produce.py]]: ...

***

From the repository root, run

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/root_division/evidence/main.py
```

The full run typically takes a few seconds. Arithmetic is integer,
`Fraction`, exact FLINT matrix arithmetic, and arithmetic modulo the
prime 101. Every failure produces a nonzero exit, also under `-O`.
No output file is written. The optional `--quick` omits the r=3
exhaustive prefix grid; it still checks the complete retained basis.

The driver checks all binary prefixes of length 3r for r=1,2,3.
For every rational order kernel it constructs integral joint-root
relations and checks both polynomial divisions, centered divisibility,
order, numerator convolution and the factor-217 contraction. Named
larger cases and the literal twelve-bit cylinder check the wrong
one-sided division and the failure of closure for an arbitrary trapped
hyperplane. A wrong-sign factor is rejected on a joint-root witness.

`assets/centered_basis.json` holds an explicit 129-by-257 integer
matrix, r=128, and the finite expected normal/evaluation data. Its
binary source is the existing `../../evidence/assets/normal_plane_obstruction.json`
relative to this evidence directory, namely
`weighted_forms/evidence/assets/normal_plane_obstruction.json`.
The checker resolves that input relative to its own file. It
reconstructs the centered equations, checks every vector exactly,
checks rank 129 and the normal-index determinant modulo 101,
and reconstructs both integral polynomial coefficient lists.
It verifies the maximum coordinate 332262, all four L778 boxes,
and the nonzero evaluated determinant of rows 0 and 1.

The same rows supply an exact one-sided relation, whose nonzero
numerator and height are checked. Together with L783's proven
threshold this certifies failure of commuting a bounded span with
the one-sided root constraint for **all** points in the smaller
H_(128,1) box. The positive finite cylinder for the first 385 macros
is checked at every individual depth, with its finite seed identity.
The exact size comparison excludes anchors through 2^839 on that
specified prefix. It asserts no infinite realization or global range.

The basis was obtained by the elementary whole-integer-kernel
restriction in `produce.py`, with exactly checked unimodular reduction
transforms. The retained evidence checks its mathematical properties
directly and does not rely on cached discovery output. The optional
producer writes only to its selected output directory and is not needed
for the ordinary replay. Its emitted family has no asserted uniform
height bound. The closure and infinite-index claims are theorems or
explicit hypotheses in
[[theory/g2_divergence/L783_weighted_root_division/_proof|L783's proof]],
not extrapolations from this finite coverage.
