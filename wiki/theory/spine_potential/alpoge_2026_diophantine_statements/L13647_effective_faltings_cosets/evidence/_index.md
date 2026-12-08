---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13647_effective_faltings_cosets/evidence
desc: |
  Structural checks for L13647: exact G_m embedding X_1 X_2 = X_0^2 boundary
  count on {2, 3}-units, single-exponential coset-defining degree bound
  (g + 2)^(2(g + 2)^2), and Ackermann-level mapping 12 + j for j = 4, 5, 6.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13647_effective_faltings_cosets/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13647_effective_faltings_cosets/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13647_effective_faltings_cosets/evidence/main.py|main.py]]: Runnable structural and constant checks for L13647.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13647_effective_faltings_cosets/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and writes no files.

**What is checked.**

1. Embedding `G_m -> P^2` via `x -> [1 : x : x^(-1)]` (`X_1 X_2 = X_0^2`): for `x = p/q` (`gcd(p, q) = 1`), primitive coordinates are `[p q : p^2 : q^2]`, so the interior coordinate `z_0 = p q` drops below `max_j |z_j|_v` at precisely the primes dividing `p * q`, giving `boundaryCount(z) = log rad(p * q)`.
2. Exact coset-defining degree bound `(g + 2)^(2 * (g + 2)^2)` at `g = 0, 1, 2`.
3. `jump^[j] vojtaConst` Ackermann level table: `j = 4 -> 16` (`CosetsUniform`), `j = 5 -> 17` (`OffCosetsWith`), `j = 6 -> 18` (`CosetListWith`).

**What the run cannot show.** `L13647` is a provisional statements-only import whose proof is unreleased; finite checks verify only the `G_m` embedding boundary count and constant formulas.
