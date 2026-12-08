---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/evidence
desc: |
  Structural checks for L13653: exact log_2(singleBound) instantiations
  including B(3, 4, 1, 0) = 2^(2^567), r = 2 hyperplane-height contradiction,
  and exact Schmidt product Lambda(x) = H_Q(x)^(-4) on 3-term S-unit sums.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/evidence/main.py|main.py]]: Runnable structural and constant checks for L13653.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and writes no files.

**What is checked.**

1. Exact base-2 logarithm of `singleBound(r, R, d, n)`, verifying `log_2 B(3, 4, 1, 0) = 2^567` and `4^3 * 4^2 = 1024`.
2. `r = 2` Ridout collapse check: `4^2 * 3^2 = 144 < B(2, 2, 1, 0)`, confirming no `x` can satisfy both conditions at `r = 2`.
3. Exact `Fraction` evaluation of `Lambda(x) = H_Q(x)^(-4)` for `r = 3, R = 4`, `L = {e_0, e_1, e_2, (1, 1, 1)}` on primitive `{2, 3}`-unit solutions `x_0 + x_1 + x_2 = 1`, verifying condition (1) holds at `n = 0` (`-(r + 1) = -4`).

**What the run cannot show.** `L13653` is a provisional statements-only import whose proof is unreleased; finite checks verify only the constant formulas, height normalization, and exact `S`-unit Schmidt product identity.
