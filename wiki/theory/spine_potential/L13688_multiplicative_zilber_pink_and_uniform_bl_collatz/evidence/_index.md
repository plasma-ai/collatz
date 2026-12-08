---
name: theory/spine_potential/L13688_multiplicative_zilber_pink_and_uniform_bl_collatz/evidence
desc: |
  Exact integer, Fraction, matrix, and complex coordinate-inversion
  verification suite (9 checks) for L13688: MixedShimura.Datum Lie
  lattice, grading, and period map for d = 2..5, post-gap Collatz root
  chain, Gamma_full chi = -2 e uniform weight delta_w = 2, 4-step
  L13676 dual-lattice inversion sign, k = 2 Kummer lift, and k >= 3
  75-line Fermat obstruction.
tags: []
sources: []
created: 2026-12-08T05:30:00Z
updated: 2026-12-08T05:30:00Z
---

# theory/spine_potential/L13688_multiplicative_zilber_pink_and_uniform_bl_collatz/evidence

[[theory/spine_potential/L13688_multiplicative_zilber_pink_and_uniform_bl_collatz/_index|..]]

[[theory/spine_potential/L13688_multiplicative_zilber_pink_and_uniform_bl_collatz/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/spine_potential/L13688_multiplicative_zilber_pink_and_uniform_bl_collatz/evidence/main.py

Exit status 0 means all 9 checks passed. Both the default run and
`--quick` complete in under one second using exact Python `int`,
`Fraction`, integer matrices, and complex arithmetic. The program reads
no external files and writes no files.

**What is checked.**

1. **`MixedShimura.Datum (d + 1)` axioms for `d = 2..5` (3 checks).**
   Verifies antisymmetry and the Jacobi identity on all basis triples
   with `|c_(ijk)| <= 2`, grading `ad(w)(ad(w) - 1)(ad(w) - 2) = 0`
   with `dim(g_0, g_1, g_2) = (1, 0, d)`, and `ad(s)^2 = 0` with
   `(1 + ad(s))(-w/2) = -w/2 + s`.
2. **Post-gap Collatz root chain, uniform weight `delta_w = 2`, and 4-step `L13676` bridge (3 checks).**
   Verifies strictly decreasing affine roots at every even step (and
   constant roots on odd runs) across three parity words, confirms
   `chi = -2 e in {0, -2}^(d+2)` for `d in {2, 3, 5, 10}`, and checks
   exact dual-lattice coordinate inversion `z_m` on a concrete index-6
   lattice `2Z x 3Z x Z` to `< 1e-12`.
3. **`L13671` `k = 2` Kummer lift and `k >= 3` obstruction (3 checks).**
   Verifies `g = 3 >= 2` and `1024` cosets (`256 * ack(23, 5)`), checks
   the concrete `{2, 3}`-unit lift `3 * 2^4 - 2 * 3^4 = -114`, and
   verifies `3 * 5^2 = 75` lines plus explicit `Q`-rational lines
   `(t, -t, 1, 1)` on `S_5`.

**What the run cannot show.** The provisional statements-only imports
`L13675`, `L13676`, and `L13671` are assumed as hypotheses; this script
verifies the algebraic, Lie-theoretic, geometric, and coordinate-inversion
steps of the deduction and its boundaries.
