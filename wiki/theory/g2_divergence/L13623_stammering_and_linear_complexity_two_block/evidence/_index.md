---
name: theory/g2_divergence/L13623_stammering_and_linear_complexity_two_block/evidence
desc: |
  Exact Fraction/integer and 256-bit flint.arb verification for L13623:
  backward convexity and exact divisibility on L1206, L9960, L9400,
  complexity and upper-density thresholds, Fibonacci/Thue-Morse/Paperfolding/
  Period-Doubling/Rudin-Shapiro/Baum-Sweet properties, and orbit harmonic
  product bounds.
tags: []
sources: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T11:08:10Z
---

# theory/g2_divergence/L13623_stammering_and_linear_complexity_two_block/evidence

[[theory/g2_divergence/L13623_stammering_and_linear_complexity_two_block/_index|..]]

[[theory/g2_divergence/L13623_stammering_and_linear_complexity_two_block/evidence/main.py|main.py]]: ...

***

The verification driver [main.py](main.py) uses exact `int`/`Fraction`
arithmetic and 256-bit `flint.arb` ball arithmetic to verify:

1. Backward convexity `x(U V^infinity) in [x_min, x_max]` and exact
   `2^(L(U) + L(V) + L(V'))` divisibility plus effective height floor on
   real positive integer followers across `L1206`, `L9960`, and `L9400`.
2. Certified 256-bit `flint.arb` thresholds `L_min / g_max` (`28.12183...`,
   `17.65484...`, `7.56910...`) and universal upper-density complexity
   floors (`1.70951...`, `17.65484...`, `5.29880...`).
3. Factor-complexity and stammering checks on Fibonacci (Sturmian),
   Thue-Morse, Regular Paperfolding, Period-Doubling, Rudin-Shapiro, and
   Baum-Sweet sequences.
4. Distinct-values harmonic product bound
   `prod(1 + 1/(3 x_r)) <= e^(1/3) (2k + 1)^(1/6)` along Collatz orbits.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13623_stammering_and_linear_complexity_two_block/evidence/main.py
```
