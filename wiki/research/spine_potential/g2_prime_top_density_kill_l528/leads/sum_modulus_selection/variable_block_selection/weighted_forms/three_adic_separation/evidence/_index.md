---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/three_adic_separation/evidence
title: Exact moving-tail, saturation and seed-Hankel evidence
desc: |
  Literal finite cylinders check all past clearing factors, moving-anchor
  growth, higher-digit separation, and tail transport. Exact joint
  saturation tests leading-coefficient traps and a prescribed basis
  construction. Bordered seed-Hankel determinants check complete scalar
  content removal and its finite height failure, without uniform escape.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T02:17:38Z
---

# Exact moving-tail, saturation and seed-Hankel evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/three_adic_separation/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/three_adic_separation/evidence/main.py|main.py]]: ...

***

This is author evidence by Plasma AI for
[[theory/g2_divergence/L779_moving_tail_weighted_separation/_index|L779's
moving-tail consumer]],
[[theory/g2_divergence/L780_primitive_seed_hankel_forms/_index|L780's
primitive seed-Hankel forms]], and the finite constructions in the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/three_adic_separation/_index|joint
saturation investigation]]. It supplies no independent tier or unbounded
selection theorem.

From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/three_adic_separation/evidence/main.py
```

The full run takes a few minutes and uses integers, exact fractions,
and the repository's FLINT dependency. It writes no files and uses no
network, PDF, or private input. The optional `--quick` checks prefix
lengths 1..4 instead of 1..6, omits the r=128 saturation construction,
and omits seed-Hankel sizes 128 and 256.
The default run executes every leg.

The full coverage is:

- All 126 binary macro words of lengths 1..6 are realized by explicit
  positive finite shortcut cylinders. Individual depths and parity steps
  are checked before comparing the macro formula, exact preceding-source
  clearing, anchor growth, and least three-adic valuation. Omitting the
  cumulative count or a clearing factor fails a retained control.
- The strict higher-digit control is the literal preceding word 010
  followed by 36 zero macros, with r=12 and t=3. Its short pair is
  Q=1-X, P=1. Its evaluation valuations agree in the old test, while
  its exact residue separates. The whole finite positive cylinder is
  executed. It is not an infinite realization or a uniform exclusion.
- The leading-image trapping family is checked at r=3,8,12,24 by
  direct rational convolution, the exact integer centered lift, its norm,
  and both evaluated valuations. The proof of the image ideal for all r
  is in the mathematical page, not inferred from these four cases.
- The eta=001 saturation and rounding example checks both coefficient
  lists. The fake certificate that divides only the leading numerator
  is rejected. The transport leg checks both choices of the initial bit,
  the order loss, actual height, and exact covariance of evaluation.
- On the retained 511-bit source, r=16 is a small positive construction
  control and r=128 is the prescribed basis-height failure. The driver
  reconstructs the centered adjacent-cancellation family using the public
  `../../centered_lift/evidence/main.py` implementation. Its only data
  input is `../../evidence/assets/normal_plane_obstruction.json`, using
  the `eta_prefix` field. Neither a success log nor a private discovery
  file supplies a vector.
- Every lattice-reduction call is checked by an exact integer
  transformation of determinant 1 or -1. Every division by three checks
  every joint coefficient. Full rank modulo three certifies completion
  of three-primary saturation; exhaustion of the stage cap raises an
  error. Direct rational convolution checks every resulting pair's
  numerator and order, and exact evaluation checks rank two.
- All 42 binary words of lengths 1, 3 and 5 check the bordered
  determinant at three integer seeds against direct rational Hankel
  determinants. The literal positive cylinder checks the valuation after
  the full scalar gcd is removed. On the retained source at sizes 32,
  128 and 256, exact integer determinants reproduce the primitive
  coefficients, content loss and height. An assignment permutation and
  integer dual potentials certify each minimum in the valuation bound.
  Size 256 defeats the all-index primitive norm estimate. Size 32
  certifies only a finite prescribed-prefix bound, and changing its
  congruent anchor by one makes the valuation test fail.

The r=128 failure is about every vector in the emitted basis. It is
not a lower bound for all vectors in its lattice, nor a counterexample
to L778's existence of a large bounded span. A finite source prefix
does not establish an infinite positive realizer. The uniform moving
threshold and saturation transfer are proved in L779's text; the
primitive form identity and conditional height criterion are proved in
L780's text. These finite tests do not replace those arguments or prove
that the favorable heights occur at unbounded nonzero indices.
