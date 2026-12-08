---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13636_abc_inequality_fields/evidence
desc: |
  Structural checks for L13636: exact tower values, strict dominance
  C_2(d, n) < C_1(d, n) via inner-exponent comparison, and non-vacuous
  rational height/radical instances.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13636_abc_inequality_fields/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13636_abc_inequality_fields/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13636_abc_inequality_fields/evidence/main.py|main.py]]: Runnable structural and constant checks for L13636.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13636_abc_inequality_fields/evidence/main.py
```

Exit status 0 means every check passed. The script uses exact Python integer arithmetic and `math.log`, reads no external files, and writes no files.

**What is checked.**

1. Exact small values of `tower(h, m)` for `h = 0, 1, 2, 3`.
2. Exact exponent comparison proving `C_2(d, n) < C_1(d, n)` for all `1 <= d <= 10`, `0 <= n <= 10` (confirming the Stage-1 redundancy quirk).
3. Non-vacuous rational instances `x = a/c` (such as `x = 1/9` from `1 + 8 = 9` and `x = 1/64` from `1 + 63 = 64`), verifying exact Weil height `h(x)` and truncated radical `rad_Q(x)`.

**What the run cannot show.** `L13636` is a provisional statements-only import whose proof is unreleased; finite checks verify only the definitions, exponent ordering, and small instances, not the general inequality.
