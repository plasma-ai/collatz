---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13662_polynomial_values/evidence
desc: |
  Structural checks for L13662: exact bijectivity of quadratic sector packings
  f_k(x, y) = (k/2) x(x-1) + x + y on {(x, y) in N^2 : y <= k x} for k = 1, 2, 3,
  and Landau O(N / sqrt(log N)) density ratio check on f(x, y) = x^2 + y^2.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13662_polynomial_values/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13662_polynomial_values/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13662_polynomial_values/evidence/main.py|main.py]]: Runnable structural and instance checks for L13662.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13662_polynomial_values/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and writes no files.

**What is checked.**

1. Non-vacuity of `SectorPacking` and `AnySector.DegreeTwo`: for `k in {1, 2, 3}`, the degree-2 polynomial `f_k(x, y) = (k * x * (x - 1)) // 2 + x + y` maps `{(x, y) in N^2 : 0 <= y <= k * x, x <= X}` bijectively onto `{0, ..., M - 1}`.
2. Landau density check on `f(x, y) = x^2 + y^2` up to `N = 2000`, verifying `|T| * sqrt(log N) / N` stays bounded (near the Landau–Ramanujan constant).

**What the run cannot show.** `L13662` is a provisional statements-only import whose proof is unreleased; finite checks verify only explicit quadratic witnesses and small-range density counts.
