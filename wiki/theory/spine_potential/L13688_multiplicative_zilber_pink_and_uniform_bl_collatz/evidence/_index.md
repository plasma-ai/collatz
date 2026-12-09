---
name: theory/spine_potential/L13688_multiplicative_zilber_pink_and_uniform_bl_collatz/evidence
desc: |
  Exact integer, Fraction, matrix, and complex coordinate-inversion
  verification suite (9 checks) for L13688: MixedShimura.Datum Lie
  lattice, grading, Killing form, IsAut, and period map for d = 1..5,
  post-gap Collatz root chain, Gamma_full chi = -2 e uniform weight
  delta_w = 2, 4-step L13676 dual-lattice inversion sign, k = 2 Kummer
  lift, and k >= 3 generic 75-line Fermat GeneralType obstruction.
tags: []
sources: []
created: 2026-12-08T05:30:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13688_multiplicative_zilber_pink_and_uniform_bl_collatz/evidence

[[theory/spine_potential/L13688_multiplicative_zilber_pink_and_uniform_bl_collatz/_index|..]]

[[theory/spine_potential/L13688_multiplicative_zilber_pink_and_uniform_bl_collatz/evidence/main.py|main.py]]: Executable verification suite for `L13688`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/spine_potential/L13688_multiplicative_zilber_pink_and_uniform_bl_collatz/evidence/main.py

Exit status 0 means all 9 checks passed. Both the default run and
`--quick` complete in under one second using exact Python `int`,
`Fraction`, integer matrices, and complex arithmetic. The program reads
no external files and writes no files.

**What is checked.**

1. **`MixedShimura.Datum (d + 1)` axioms for `d = 1..5` (3 checks).**
   Verifies antisymmetry and the Jacobi identity on all basis triples
   with `|c_(ijk)| <= 2 <= d + 1`, grading `ad(w)(ad(w) - 1)(ad(w) - 2) = 0`
   with `dim(g_0, g_1, g_2) = (1, 0, d)` and ambient Killing value
   `B_g(e_0, e_0) = 4 d`, and `IsAut` translation form plus `ad(s)^2 = 0`
   with `(1 + ad(s))(-w/2) = -w/2 + s`.
2. **Post-gap Collatz root chain, uniform weight `delta_w = 2`, and 4-step `L13676` bridge (3 checks).**
   Verifies strictly decreasing affine roots at every even step (and
   constant roots on odd runs) across three parity words, confirms
   `chi = -2 e in {0, -2}^(d+2)` for `d in {2, 3, 5, 10}`, and checks
   exact dual-lattice coordinate inversion `z_m` on a concrete index-6
   lattice `2Z x 3Z x Z` to `< 1e-12`.
3. **`L13671` `k = 2` Kummer lift and `k >= 3` obstruction (3 checks).**
   Verifies `g = 3 >= 2` and `1024` cosets (`256 * ack(23, 5)`), checks
   the concrete `{2, 3}`-unit lift `3 * 2^4 - 2 * 3^4 = -114`, and
   and enumerates all `3 * 5^2 = 75` distinct projective lines over `C`
   on the generic `k = 4, d = 5` Fermat hypersurface
   `2 X_1^5 + 3 X_2^5 + 5 X_3^5 + 7 X_4^5 = Z^5` (with `omega_2 mu` in
   the final `Z` coordinate), verifying exact vanishing and pairwise
   distinctness.

**What the run cannot show.** The provisional statements-only imports
`L13675`, `L13676`, and `L13671` are assumed as hypotheses; this script
verifies the algebraic, Lie-theoretic, geometric, and coordinate-inversion
steps of the deduction and its boundaries.
