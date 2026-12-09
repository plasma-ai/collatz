---
name: theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions/evidence
desc: |
  Exact rational and 110-dps mpmath interval verification for L13723:
  fixed-d rational cycle controls, fixed-macro recurrence and v_2(R_w)
  checks, block-Toeplitz Cauchy-Binet inequalities through J = 100 equal
  slopes and J = 50 single-exceptional slopes, cyclotomic Phi_b(9, 8)
  divisor sum for 19 distinct slopes d(1..18, 39), substitution
  simulation for Theta(L^(1 + 1/j)), growing-hole Toeplitz log_9 8, and
  Hankel determinant checks for 0^1 1^2 0^3 1^4... .
tags: []
sources: []
created: 2026-12-08T14:50:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions/evidence

[[theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions/_index|..]]

[[theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions/evidence/main.py|main.py]]: Verification driver for L13723.

***

The verification driver [main.py](main.py) uses exact `int`/`Fraction`
arithmetic and 110-dps `mpmath.iv` interval arithmetic to verify:

1. **Clause (a) boundary controls:** Exact verification that fixed-$d$
   positive odd-denominator rational cycles exist ($x = 1$ on
   $(10)^\infty$ and $x = 29/5$ on $(10110)^\infty$), confirming the
   necessity of $d \to \infty$ in Clause (a).
2. **Clause (b):** Exact fixed-macro recurrence $8 h_{i + 1} = 9 h_i + s_i$
   and $v_2(R_w) \ge 3 J$ checks on finite prefixes, 110-dps enclosure of
   $\log_9 8 = 0.946394\dots$, $9^{12} < 8^{13}$, and exact Cauchy–Binet
   Hankel determinant nonvanishing and $2$-adic valuation for
   $0^1 1^2 0^3 1^4 \cdots$ ($k = 2 \dots 5$).
3. **Clause (c):** Exact integer inequality
   $8^{4 D^2 + 8 h D + 7 h^2} > 9^{(2 D + h)^2}$ and exact phase-rank
   sum $D = J + (h - 1)^2$ for all $1 \le J \le 100$ (equal slopes) and
   all $1 \le J \le 50$ (single exceptional slope,
   $D = J + 2 h(h - 1)$).
4. **Clause (d):** Exact rational computation of the cyclotomic
   $\Phi_b(9, 8)$ divisor sum $L$ over all $16$ divisors $g \mid 210$
   for the 19 distinct slopes $d(1, \dots, 18, 39)$, certifying
   $8^{93} > 9^{88}$ and $(A + V_2)\cdot 88 > (A - V_3 - L/210)\cdot 93$,
   plus $8^{32} > 9$ and direct simulation of the substitution
   $A \mapsto A B P C_j R, B \mapsto B^{32}, C_i \mapsto C_i C_{i-1}$
   verifying exact island lengths $g(n) = \sum_{i = 0}^j \binom{n}{i}$
   for $j = 2, 3, 4, 5$.

## What the run cannot show

This driver checks all exact algebraic inequalities, fixed-$d$ controls,
cyclotomic sums, substitution island lengths, and small-order Hankel
determinants in the proof of L13723; the Rauzy-graph Hilbert polynomial
argument and Schlickewei (1977) applications are proved on
[the proof page](../_proof.md).

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions/evidence/main.py
```
