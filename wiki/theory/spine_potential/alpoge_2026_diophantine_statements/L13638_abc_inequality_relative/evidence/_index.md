---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13638_abc_inequality_relative/evidence
desc: |
  Structural checks for L13638: specialization k = Q matching L13636
  SharpInequalityFixedDegree, strict discriminant-slope dominance of
  SlopeOneExplicit over L13636 Conjunct 3, and SlopeTwoExplicit exponents.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13638_abc_inequality_relative/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13638_abc_inequality_relative/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13638_abc_inequality_relative/evidence/main.py|main.py]]: Runnable structural and constant checks for L13638.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13638_abc_inequality_relative/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and writes no files.

**What is checked.**

1. Specialization of `RelativeForm` to `k = Q` (`|D_Q| = 1`, `[Q:Q] = 1`), verifying exact agreement with `C_2(r, n)` in `L13636`.
2. Strict dominance of `SlopeOneExplicit` discriminant multiplier `2^(2^13 * (t+2))` over `L13636` Conjunct 3's `2^(2^(2^16 * (t+2)))` for `t = 0..10`.
3. Exact `SlopeTwoExplicit` exponent checks (`(4096 * (t+1))^864` and `2^60`).

**What the run cannot show.** `L13638` is a provisional statements-only import whose proof is unreleased; finite checks verify only the constant formulas and specialization identities.
