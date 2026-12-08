---
name: theory/g2_divergence/L13724_explicit_substitution_height_slopes_and_stretched_exponential_floors/evidence
desc: |
  Exact rational and 110-dps mpmath interval verification for L13724:
  two-state 1/(2 log_2 3), Rudin-Shapiro and Baum-Sweet slopes,
  Fibonacci and Tribonacci slopes, Paperfolding Hadamard bound,
  knife-edge floor(exp(4 sqrt(j))) gates, and exact 2-adic lattice
  reduction for ordinary cubes j^3 through N = 2048.
tags: []
sources: []
created: 2026-12-08T14:55:00Z
updated: 2026-12-08T14:55:00Z
---

# theory/g2_divergence/L13724_explicit_substitution_height_slopes_and_stretched_exponential_floors/evidence

[[theory/g2_divergence/L13724_explicit_substitution_height_slopes_and_stretched_exponential_floors/_index|..]]

[[theory/g2_divergence/L13724_explicit_substitution_height_slopes_and_stretched_exponential_floors/evidence/main.py|main.py]]: Verification driver for L13724.

***

The verification driver [main.py](main.py) uses exact `int`/`Fraction`
arithmetic and 110-dps `mpmath.iv` interval arithmetic to verify:

1. **Clause (a):** 110-dps enclosure of $1/(2\log_2 3) = 0.315464876785... > 3/10$
   and exact telescoping identity $C_0 + A f(X)$ on Thue–Morse,
   Period-Doubling, and Mephisto Waltz tiles.
2. **Clause (b):** 110-dps enclosures of `20019/90200 = 0.221940133037...`,
   `1/4 + 249920/(12000 * 15 * 1800) = 0.250771358024...`, Fibonacci
   `0.287156163619... > 7/25`, Tribonacci `0.172223903080... > 1/6`,
   and Paperfolding Hadamard bound $(900\sqrt{3143})^{3143} < 3^{40000}$.
3. **Clause (c):** Exact knife-edge $\lfloor e^{4\sqrt{j}}\rfloor$
   gates ($6\ln 2 \ln 44 < 16$, $s k > (1 - s)(k + 2\alpha/44)$, and
   $\alpha s + \delta/7 + (8/7)(1/16) < 1$).
4. **Clause (d):** Exact $2$-adic Lagrange lattice reduction of
   $x_2 = -1 - \sum 3^j (2/3)^{j^3} \bmod 2^N$ across all
   $1 \le N \le 2048$ certifying $2\log_2 H > N - 19$ on that range.

## What the run cannot show

To keep default evidence replay under five seconds, this driver does
not re-run the full $\mathbb{F}_4$/$\mathbb{F}_5$/mod-$p$
polynomial-kernel rank sweeps for Rudin–Shapiro, Baum–Sweet,
Paperfolding, and Leech, nor the `71s` full $2^{20}$-depth 512-bit
block lattice-reduction certificates and sharp witnesses at
$N = 127464, 548463, 34122$. Those finite certificates were
independently verified under `-O` during development.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13724_explicit_substitution_height_slopes_and_stretched_exponential_floors/evidence/main.py
```
