---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/module_saturation/evidence
title: Exact module and primitive-repair controls
desc: |
  Checks a finite determinant defect and its integral repair, the missing
  factor two, an explicit binary primitive-cancellation cost family, its
  cheap alternative, and the derivative quotient identity.
tags: []
sources: []
created: 2026-10-21T06:13:22Z
updated: 2026-10-21T06:13:22Z
---

# Exact module and primitive-repair controls

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/module_saturation/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/module_saturation/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/module_saturation/evidence/main.py`
from the repository root. The full run takes less than a minute using
integer and Fraction arithmetic and exact FLINT determinants, with one
FLINT thread. It writes no files. `--quick` omits three intermediate
family parameters and retains the large failure witness.

All inputs are literal formulas in the driver. It imports the inspected
centered lift, convolution, division, finite-cylinder and small-kernel
helpers from `weighted_forms/root_division/evidence/main.py`, relative
to the source path. There is no private input, search result or cached
success dependency. Failed checks exit nonzero under Python `-O`.

For `eta=010110010111`, r=4, the driver verifies the normal determinant,
the full and lower-degree kernel dimensions, an integral 2C product,
the determinant gcd `X^13 C`, and an integral repair with gcd `X^13`
and evaluated rank two. Its wrong-factor control has centered coordinate
`3211/2` when multiplying by C alone.

For r=5,7,15,31,63,127, it constructs exactly the single-event prefixes
and polynomial pairs in the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/module_saturation/_index|module
investigation]]. It checks their pair identity and monomial determinant,
the closed normal determinant modulo 101, the unit full-kernel basis,
the codimension-one chosen module, the primitive cancellation coefficients,
the ambient-degree quotient coordinate, its scalar content one, and
the norm-one alternative.
At r=127 the primitive quotient exceeds `n^8 H_1^2 3211` by exact
integer comparison. The program does not estimate this comparison with
floating-point logarithms.

Small finite cylinders check actual individual depths. Their integer
anchors also test the derivative functional identity on explicit joint
roots; no infinite realizer or small fixed seed is inferred. A deliberately
omitted factor 729 fails that identity. The program checks the paid box
and fifth-power inequalities used in the relation count at the stated
parameters. The dimension estimate for all levels follows from the
textual integer-fiber proof, not those comparisons.

The chosen trapped subspaces are explicitly distinguished from the span
of **all** bounded vectors: the latter is full on every family prefix.
The driver does not refute the saturation existence condition or prove
the uniform positive-realizer exclusion. It checks a specified failed
cost estimate and its finite repairs at author standing.
