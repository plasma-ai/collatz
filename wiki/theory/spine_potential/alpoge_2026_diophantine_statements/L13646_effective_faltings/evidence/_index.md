---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13646_effective_faltings/evidence
desc: |
  Structural checks for L13646: exact coeffHeight calculation on projective
  Weierstrass equations, Bosma-Lenstra complete addition-law parameter count
  on elliptic curves in P^2, and r = 0 product-formula height edge case.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13646_effective_faltings/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13646_effective_faltings/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13646_effective_faltings/evidence/main.py|main.py]]: Runnable structural and witness checks for L13646.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13646_effective_faltings/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and writes no files.

**What is checked.**

1. Exact `coeffHeight` sum `sum_alpha log H_Q(p_alpha)` on a sample homogeneous cubic `Y^2 Z - X^3 - A X Z^2 - B Z^3` over `Q`.
2. Projective elliptic-curve complete difference-law parameter budget: `r = 2`, `m = 1` (single cubic), `n = 2` (Bosma–Lenstra pair of bidegree-(2,2) laws), `m + n + r = 5`, total degree `<= 4`.
3. Product-formula edge case at `r = 0`: `log H_Q((z_0,)) = log 1 = 0` for any nonzero `z_0 in Q^*`.

**What the run cannot show.** `L13646` is a provisional statements-only import whose proof is unreleased; finite checks verify only the height definitions and small parameter budgets.
