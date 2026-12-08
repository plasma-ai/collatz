---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13640_bogomolov_miyaoka_yau/evidence
desc: |
  Structural checks for L13640: exact C^1 continuity and orbifold-minimization
  identity for rho(g, s), Cornalba-Harris slope (2g+1)/(g-1) * (2g-2) = 4g+2,
  and Riemann-Roch pluricanonical ranks (2m-1)(g-1).
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13640_bogomolov_miyaoka_yau/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13640_bogomolov_miyaoka_yau/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13640_bogomolov_miyaoka_yau/evidence/main.py|main.py]]: Runnable structural and identity checks for L13640.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13640_bogomolov_miyaoka_yau/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and writes no files.

**What is checked.**

1. Exact `Fraction` continuity and derivative match of `rho(g, s)` at the seam `s = (g - 1) / 3` (`rho = g - 1`, slope `3` from both sides), plus `rho(g, s) < 2g - 2` for all finite `s > 0` and exact agreement with `min_{u in (0, 1]} ((2g-2)(1-u) + 3s u^2)`.
2. Exact Cornalba–Harris/Xiao identity `((2g + 1) / (g - 1)) * (2g - 2) = 4g + 2` for `g = 2..20`.
3. `RankEq` formula `rank M_1 = g`, `rank M_m = (2m - 1)(g - 1)` for `m >= 2`, verifying `rank M_2 = 3(g - 1)`.

**What the run cannot show.** `L13640` is a provisional statements-only import whose proof is unreleased; finite checks verify only the local invariant formulas and algebraic identities.
