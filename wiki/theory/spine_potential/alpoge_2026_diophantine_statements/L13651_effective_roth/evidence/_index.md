---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13651_effective_roth/evidence
desc: |
  Structural checks for L13651: exact log_2 exponent of rothExplicitThreshold,
  monotonicity and dominance over ridoutExplicit at S = empty, and sample
  quadratic/cubic irrational rational approximations.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13651_effective_roth/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13651_effective_roth/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13651_effective_roth/evidence/main.py|main.py]]: Runnable structural and constant checks for L13651.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13651_effective_roth/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and writes no files.

**What is checked.**

1. Exact base-2 logarithm `log_2 T(e, n) = 2^64 * (n+1)^6 * (floor(log_2(e*(n+1))) + 2)^5` at `(e, n) = (2, 0)` and `(3, 1)`, plus strict monotonicity in `e` and `n`.
2. Comparison showing `log_2 T(e, n)` is strictly smaller than `log_2 ridoutExplicit(e, n)` at `(e, n) = (2, 0)`.
3. Non-vacuous sample approximations to `2^(1/3)` (`f(X) = X^3 - 2`, `e = 3`, `||f||_1 = 3`), verifying `|alpha - x/y| > y^(-3)` on continued-fraction convergents.

**What the run cannot show.** `L13651` is a provisional statements-only import whose proof is unreleased; finite checks verify only the threshold formula and sample approximations.
