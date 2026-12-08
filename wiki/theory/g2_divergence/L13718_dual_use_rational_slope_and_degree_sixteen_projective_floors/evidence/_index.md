---
name: theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/evidence
desc: |
  Exact rational and 140-dps mpmath interval verification for L13718:
  finite-m quadratic dual-use cascade (> 0.21921), fine-grid fixed
  points, degree-16 Hasse-derivative pigeonhole/specialization/Hensel
  density bounds (> 0.30005, density < 2^(-0.0003 h)), and exact 3-adic
  odd-step halving (> 0.3025).
tags: []
sources: []
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T14:35:00Z
---

# theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/evidence

[[theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/_index|..]]

[[theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/evidence/main.py|main.py]]: Verification driver for L13718.

***

The verification driver [main.py](main.py) uses exact `int`/`Fraction`
arithmetic and 140-dps `mpmath.iv` interval arithmetic to verify:

1. **Clause (a):** Exact $1 / m$ monotonicity numerator $> 0.22$,
   two-step cascade `0.2185 -> 0.21917 -> 0.21921`, discrete `floor`
   verification at $m \in \{100, 200, 500, 1000, 10000\}$, and 140-dps
   enclosure of $\alpha (2 - \alpha) / 3 = 0.21927295758335045129...$.
2. **Clause (b):** Exact degree-16, 10-contact Hasse-derivative
   pigeonhole inequality, specialization bound $> 0.30005$, Lagrange
   and Sylvester discriminant bounds $< 2^{180}$, strict Hensel margin
   $n_e > v_3(\Delta)$ across all $e \in \{2, \dots, 16\}$, per-degree
   density saving $> 0.000369$, and 140-dps enclosure of
   $1 / (2\alpha) = 0.31546487678572871854...$.
3. **Clause (c):** Exact odd-step numerator-plus-denominator halving
   and exact $v_3$ decrement by $1$ across reduced fractions with
   $9 \mid q$, plus the shifted-grid floor $> 0.3025 N$.

## What the run cannot show

This driver checks every algebraic inequality, interval enclosure, and
finite arithmetic identity in the proof of L13718; it does not replace
reading the proof of the grid encoding and Hensel-lifting deduction on
[the proof page](../_proof.md).

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/evidence/main.py
```
