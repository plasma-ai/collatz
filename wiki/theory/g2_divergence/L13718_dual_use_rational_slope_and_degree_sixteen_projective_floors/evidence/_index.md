---
name: theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/evidence
desc: |
  Exact rational and 140-dps mpmath interval verification for L13718:
  unrestricted linear seed bound (> 0.2074 for even m' >= 88), finite-m
  quadratic dual-use cascade (> 0.21921), fine-grid fixed points,
  degree-16 Hasse-derivative pigeonhole/specialization/Hensel density
  bounds (> 0.30005, density < 2^(-0.0003 h)), and exact 3-adic odd-step
  halving (> 0.3025).
tags: []
sources: []
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/evidence

[[theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/_index|..]]

[[theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/evidence/main.py|main.py]]: Verification driver for L13718.

***

The verification driver [main.py](main.py) uses exact `int`/`Fraction`
arithmetic and 140-dps `mpmath.iv` interval arithmetic to verify:

1. **Seed Lemma:** Exact linear finite-grid budget (`log_2 J / h' < 1/13000`),
   tail dominance (`6251/13000 < delta`), and slope bound `> 0.2074` for
   all even `m' >= 88`, `N' >= 2^999`, plus odd-denominator orbit
   controls (including `3 | q` and `a = 2^N - 2`).
2. **Clause (a):** Exact $1 / m$ monotonicity numerator $> 0.22$,
   three-step cascade `0.2074 -> 0.2185 -> 0.21917 -> 0.21921`, discrete
   `floor` verification (with `1 <= ell < t < D < m`) across all three
   steps at $m \in \{100, 200, 500, 1000, 10000\}$, and 140-dps
   enclosure of $\alpha (2 - \alpha) / 3 = 0.21927295758335045129...$.
3. **Clause (b):** Exact degree-16, 10-contact Hasse-derivative
   pigeonhole inequality (using the $\ell^1$ bound on $S$), specialization
   bound $> 0.30005$, Lagrange and Sylvester discriminant bounds
   $< 2^{180}$, strict Hensel margin $n_e > v_3(\Delta)$ across all
   $e \in \{2, \dots, 16\}$, per-degree density saving $> 0.000369$, and
   140-dps enclosure of $1 / (2\alpha) = 0.31546487678572871854...$.
4. **Clause (c):** Exact odd-step numerator-plus-denominator halving
   and exact $v_3$ decrement by $1$ across reduced fractions with
   $3 \mid q$ (covering both $v_3(q) = 1$ and $v_3(q) \ge 2$), plus the
   shifted-grid floor $> 0.3025 N$ with error terms.

## What the run cannot show

This driver checks every algebraic inequality, interval enclosure, and
finite arithmetic identity in the proof of L13718; it does not replace
reading the proof of the grid encoding, quadratic dual-use elimination,
and Hensel-lifting deduction on [the proof page](../_proof.md).

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/evidence/main.py
```
