---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13650_effective_ridout/evidence
desc: |
  Structural checks for L13650: exact p-adic valuation/norm calculations,
  non-vacuity on quadratic irrationals with S = {2, 3}, and inner-exponent
  checks for ridoutExplicit(d, t).
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13650_effective_ridout/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13650_effective_ridout/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13650_effective_ridout/evidence/main.py|main.py]]: Runnable structural and instance checks for L13650.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13650_effective_ridout/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and writes no files.

**What is checked.**

1. Exact `l`-adic norm product `prod_{l in S} |x|_l |y|_l` on coprime integer pairs `(x, y)` for `S = {2, 3}`, verifying `|x|_l |y|_l <= 1` and exact denominator cancellation.
2. Sample quadratic irrational `alpha = sqrt(2)` (`f(X) = X^2 - 2`, `||f||_1 = 3`, `d = 2`): verifies that Pell convergents coprime to `6` satisfy the Ridout bound `> y^(-3)`, while the `{2, 3}`-smooth convergent `(17, 12)` falls below `12^(-3)` (confirming that the threshold `C(d, t)` cannot be dropped).
3. Exact inner-exponent structure of `ridoutExplicit(d, t)` at `(d, t) = (2, 0)` and monotonicity in `d, t`.

**What the run cannot show.** `L13650` is a provisional statements-only import whose proof is unreleased; finite checks verify only the definitions, small instances, and constant structure.
