---
name: theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/evidence
desc: |
  Pure-Python 60-digit mpmath.iv and exact integer/rational verification
  suite for L13707 checking 1/ln 2 bounds, Pade nonvanishing determinant
  and Lucas odd-prime divisibility, small-depth H_3(f) submultiplicativity,
  saving > 0.056032, escape entropy inequalities for 3x+d and 5x+1, and
  4-map control counts.
tags: []
sources: []
created: 2026-12-08T15:00:00Z
updated: 2026-12-08T15:00:00Z
---

# theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/evidence

[[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_index|..]]

[[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/evidence/main.py|main.py]]: ...

***

The verification driver [main.py](main.py) runs 60-digit `mpmath.iv` interval
arithmetic and exact integer/rational checks to verify:

1. Clause (b): $1/\ln 2 \in (1.44268, 1.44271)$, exact Padé nonvanishing
   determinant at $x = -8$ and Lucas odd-prime divisibility on sample
   $(u, n, \ell)$ triples, exact small-depth cubic pair-correlation energy
   $H_3(f) = \sum_v (\sum_x f(x) f(x+v))^3 = \sum_{v, w} P_f(v, w)^2$,
   saving $> 56032561249/10^{12} > 0.056032$ ($> 15{,}980\times$ Nashida's
   recorded $3.5061397667... \times 10^{-6}$), and exact 4-map control
   counts `(367, 367, 367, 1916)` on $[8192, 16384)$ for $j = 1..14$.
2. Clause (c): exact escape inequalities for `3x+d` ($H(\mathrm{Bin}(4, t)) \le 33/16$,
   $(41/8)(3/8)(33/16) = 4059/1024 < 4$) and `5x+1` ($5^{31} > 63\cdot 2^{66}$,
   $2^{137} > 5^{59}$, $2^{65} < 5^{28}$, $\frac{1}{2}\log_2(2\pi e \cdot 43/12) < 3$,
   $16(2/7) 3 < 14$).

## What the run cannot show

To keep default verification under 5 seconds, [main.py](main.py) verifies
the Padé algebraic identities, small-depth $H_3(f)$, exact saving margins,
escape inequalities, and 4-map control live. The full 4-D cell subdivision
(`1,874` vertices, `873` accepted cells), depth-12 binary convolution
(`H_3(f) mod 2^64 = 7901d800145eaa01`), depth-8 Base-3 C $\ell^3$-norm
replay (`48372880`), and full carry-automaton replays (`\approx 45\text{s}`)
were independently verified separately.

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/evidence/main.py
```
