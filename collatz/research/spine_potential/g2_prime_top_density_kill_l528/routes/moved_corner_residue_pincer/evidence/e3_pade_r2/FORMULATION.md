---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/evidence/e3_pade_r2/FORMULATION
title: The r=2 Padé determinant leg — formulation
desc: |
  Formulation of the r=2 Padé determinant leg: determinant_probe.py
  re-runs the Palojärvi–Seppälä m=2 determinant on all 4,032 regime
  pairs (ratio exactly -1/24), the 266,240-triple rescaling sweep
  and the v_3 wall, with two firing mutation controls;
  independent_h1.py proves the polynomial identity
  det = -(1/24)(alpha_1 alpha_2 (alpha_1 - alpha_2))^3 by grid, so
  nonvanishing at r = 2 is free for every distinct pair. Exact
  Fraction arithmetic; exit 0 each.
tags: []
sources: []
created: 2026-07-31T03:37:04Z
updated: 2026-07-31T03:37:04Z
---

# The r=2 Padé determinant leg — formulation

***

Exact `Fraction` arithmetic throughout.

The page asserts (probe record, staircase-Padé wedge): the literal
Palojärvi–Seppälä `m = 2, k = 1, t = 1` determinant is nonzero on all
4,032 ordered distinct regime pairs `1 <= d_i, g_i <= 8` with ratio to
the powered alternant exactly `-1/24`; the 266,240-triple rescaling
sweep (`1 <= d, g <= 64`, `-32 <= s <= 32`) admits no exception; and
every `alpha = q - 1 = (3^d - 2^{d+g})/2^{d+g}` has `v_3(alpha) = 0`
identically. This leg makes those machine results re-runnable in-repo.

`determinant_probe.py` (the driver): constructs the rational
pre-denominator-clearing Lemma-4.2 matrix from the source's printed
formulas, checks all 4,032 regime pairs (raw ratio `-1/24`; cleared by
`d_2, d_3, d_4 = (2, 6, 12)`, product 144, ratio `-6` — both
normalizations), runs the full rescaling sweep, and carries two
mutation controls (a perturbed entry and the misparenthesized
determinant formula, both rejected). Exit 0 = green.

`independent_h1.py` (independent implementation from the source's
printed formulas, not from the driver): the raw ratio at five
arbitrary parameter pairs including non-regime values; the clearing
factors; the `v_3` wall on all `(d,g) ∈ [1,64]^2`; and the
polynomial-identity grid proof —
`det = -(1/24)(alpha_1 alpha_2 (alpha_1 - alpha_2))^3` identically
(residual per-variable degree `<= 7`; the grid gives 20 points per
line after diagonal removal, `>= 8` needed), so nonvanishing at
`r = 2` is free for EVERY distinct pair of nonzero parameters, and the
4,032-pair sweep is a corollary rather than the evidence. Exit 0 =
green.

Scope honesty: the `v_3` wall is a one-line fact (`3 | 3^d`,
`3 ∤ 2^{d+g}`), and the 266,240-triple sweep verifies the tautology
`v_3(3^s alpha · 3^{-s}) = v_3(alpha) = 0` — it reproduces the
advertised scope and carries no independent weight beyond the
one-liner.

Re-run (both exit 0 = green):

```sh
python3 determinant_probe.py
python3 independent_h1.py
```
