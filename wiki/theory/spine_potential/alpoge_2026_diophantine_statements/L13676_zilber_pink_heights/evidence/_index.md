---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13676_zilber_pink_heights/evidence
desc: |
  Structural checks for L13676: Minkowski torsion-freeness verification of
  SL_2(Z) congruence subgroup Gamma(3) (confirming why 3 | M is required in
  AnyModelBounds), towerBound height formula n^2 + 99, and SizeAtMost checks.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13676_zilber_pink_heights/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13676_zilber_pink_heights/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13676_zilber_pink_heights/evidence/main.py|main.py]]: Runnable structural and congruence-subgroup checks for L13676.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13676_zilber_pink_heights/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and writes no files.

**What is checked.**

1. Minkowski torsion-freeness check for `3 | M`: any elliptic element `A in SL_2(Z)` of finite order `2, 3, 4, 6` has trace in `{-2, -1, 0, 1}`, whereas `A = I (mod 3)` forces `tr(A) = 2 (mod 3)`; confirms `tr(A) != 2 (mod 3)` for `tr in {-2, 0, 1}` and `-I = I (mod 2)` (showing why `M = 2` fails while `M = 3` kills all finite-order elements in `SL_2(Z)`).
2. `towerBound` height parameter `n^2 + 99` for `n = 0..5` and strict monotonicity in `n`.
3. `SizeAtMost R P` check for the `x_j = 0` edge case (`P(X) = X` has `deg = 1`, `max|coeff| = 1`, so `SizeAtMost 1 P`).

**What the run cannot show.** `L13676` is a provisional statements-only import whose proof is unreleased; finite checks verify only the torsion-freeness mechanism, tower parameter formulas, and edge-case polynomial bounds.
