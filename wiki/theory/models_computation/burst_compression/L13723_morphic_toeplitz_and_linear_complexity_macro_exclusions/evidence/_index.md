---
name: theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions/evidence
desc: |
  Exact rational and 110-dps mpmath interval verification for L13723:
  block-Toeplitz Cauchy-Binet inequalities through J = 100 equal slopes
  and J = 50 single-exceptional slopes, cyclotomic Phi_b(9, 8) divisor
  sum for 19 distinct slopes d(1..18, 39), growing-hole Toeplitz log_9 8,
  and Hankel determinant checks for 0^1 1^2 0^3 1^4... .
tags: []
sources: []
created: 2026-12-08T14:50:00Z
updated: 2026-12-08T14:50:00Z
---

# theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions/evidence

[[theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions/_index|..]]

[[theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions/evidence/main.py|main.py]]: Verification driver for L13723.

***

The verification driver [main.py](main.py) uses exact `int`/`Fraction`
arithmetic and 110-dps `mpmath.iv` interval arithmetic to verify:

1. **Clause (b):** 110-dps enclosure of $\log_9 8 = 0.946394...$,
   $9^{12} < 8^{13}$, and exact Cauchy–Binet Hankel determinant
   nonvanishing and $2$-adic valuation for $0^1 1^2 0^3 1^4 \cdots$
   ($k = 2..5$).
2. **Clause (c):** Exact integer inequality
   $8^{4 D^2 + 8 h D + 7 h^2} > 9^{(2 D + h)^2}$ for all
   $1 \le J \le 100$ (equal slopes, $D = J + (h - 1)^2$) and all
   $1 \le J \le 50$ (single exceptional slope, $D = J + 2 h(h - 1)$).
3. **Clause (d):** Exact rational computation of the cyclotomic
   $\Phi_b(9, 8)$ divisor sum $L$ over all $16$ divisors $g \mid 210$
   for the 19 distinct slopes $d(1, \dots, 18, 39)$, certifying
   $8^{93} > 9^{88}$ and $(A + V_2)\cdot 88 > (A - V_3 - L/210)\cdot 93$,
   plus $8^{32} > 9$ and $\Theta(n^j)$ island growth for $j = 2, 3$.

## What the run cannot show

This driver checks all exact algebraic inequalities, cyclotomic sums,
and small-order Hankel determinants in the proof of L13723; the
Rauzy-graph Hilbert polynomial argument, Devyatov (2018) citation, and
Schlickewei (1977) applications are proved on
[the proof page](../_proof.md).

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions/evidence/main.py
```
