---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13656_four_term_equation/evidence
desc: |
  Structural checks for L13656: exact verification that h(c^(-1)) > h(c) on
  coprime prime-power quadruples, small Ackermann values, and non-vanishing
  2-term subsum checks on N = 7 weighted Fermat instances.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13656_four_term_equation/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13656_four_term_equation/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13656_four_term_equation/evidence/main.py|main.py]]: Runnable structural and constant checks for L13656.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13656_four_term_equation/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and writes no files.

**What is checked.**

1. Exact projective height comparison for `c = (2^7, 3^7, 5^7, 1)` over `Q`: `H(c) = 5^7` whereas `H(c^(-1)) = 30^7`, confirming why `logHeight(c^(-1))` (not `logHeight(c)`) is essential.
2. Small Ackermann function values `ack(0..3, n)` verifying the recursion definition.
3. Non-vacuous `N = 7` weighted Fermat instance `c_0 x_0^7 + c_1 x_1^7 + c_2 x_2^7 + c_3 x_3^7 = 0` off trivial lines (including the 3-term boundary case `x_3 = 0`).

**What the run cannot show.** `L13656` is a provisional statements-only import whose proof is unreleased; finite checks verify only height identities, Ackermann base values, and small instances.
