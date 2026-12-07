---
name: theory/spine_potential/L13626_quantitative_tame_count_and_adaptive_obstruction/evidence
desc: |
  Certified 256-bit flint.arb verification for L13626: 10000/9273 =
  1.0783996... excess slope and full simulation of the greedy adaptive
  word w^(beta) for beta in {9273/10000, 1/2, 1/5} verifying invariants,
  bit-level H(t), pd clearance <= 4, infinite d_j = 1, and convergent tail
  sum.
tags: []
sources: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T11:08:10Z
---

# theory/spine_potential/L13626_quantitative_tame_count_and_adaptive_obstruction/evidence

[[theory/spine_potential/L13626_quantitative_tame_count_and_adaptive_obstruction/_index|..]]

[[theory/spine_potential/L13626_quantitative_tame_count_and_adaptive_obstruction/evidence/main.py|main.py]]: ...

***

The verification driver [main.py](main.py) runs 256-bit certified
`flint.arb` ball arithmetic to verify:

1. Excess-floor slope `10000/9273 in (1.0783996, 1.0783997)` and strip
   constants `Delta_1 + Delta_2 < 0`, `Delta_1 - Delta_2 > -1`.
2. Direct certified simulation of the greedy adaptive word `w^(beta)`
   for `beta in {9273/10000, 1/2, 1/5}` over `max(5000, j_0 + 2000)`
   blocks (`max(1500, j_0 + 600)` in `--quick`), confirming strict
   decision separation (`R_j <= f(j)` vs `R_j > f(j)`), global upper
   bound `R_j <= f(j) + Delta_2`, post-`j_1` trapping strip, bit-level
   `H(t) > f(j) - 1`, pd property and clearance `<= 4` on every anchor,
   abundant `d_j = 1` blocks, and tail sum strictly below
   `3 * 2^beta / (j_1 + 1)`.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/spine_potential/L13626_quantitative_tame_count_and_adaptive_obstruction/evidence/main.py
```
