---
name: theory/g2_divergence/L13600_complete_bivariate_mg1_and_hybrid_bisection/evidence
desc: |
  Exact rational and 256-bit arb checks for L13600: Step 1 L591(A.1)
  constants (< 2^51), exact Step 6 rational surpluses across all four
  g-intervals, discrete lattice check, (MG_1^term) separation,
  threshold L >= 2^80, and hybrid entrances C_2^hyb = 45, C_3^hyb = 79.
tags: []
sources: []
created: 2026-12-07T09:42:30Z
updated: 2026-12-07T10:07:22Z
---

# theory/g2_divergence/L13600_complete_bivariate_mg1_and_hybrid_bisection/evidence

[[theory/g2_divergence/L13600_complete_bivariate_mg1_and_hybrid_bisection/_index|..]]

[[theory/g2_divergence/L13600_complete_bivariate_mg1_and_hybrid_bisection/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13600_complete_bivariate_mg1_and_hybrid_bisection/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L13600_complete_bivariate_mg1_and_hybrid_bisection/evidence/main.py --quick
```

## What is checked

Using exact `fractions.Fraction` arithmetic and 256-bit `flint.arb`
ball enclosures, [main.py](main.py) verifies:

- **Clause (a) `L591(A.1)` constants:** integer parameter checks
  `A_1 = 3 > 4 ln 2`, `A_2 = 5 > 4 ln 3`, `A_3 <= 2(1 + log_2 H)` for
  `H = 1..199`, `1 + ln(5/2) + 11 ln 2 < 11`, and certified total
  4-root constant `< 2^51`.
- **Clause (b) Step 6 exact rational surpluses:** exact vertex
  minimization over all subdivision vertices of the four `g`-intervals
  (`47/500`, `18673/140000`, `19953/140000`, `19/100`), `a = (12/7) g < s`,
  `y x^(l_*) <= 2^(-M/5000)`, archimedean margins, discrete lattice
  counts at `m = 1000` (`m = 400` with `--quick`), `(MG_1^term)`
  separation `(p_end - t_1)/N > 0.066`, and threshold `L >= 2^80`.
- **Clause (c) hybrid entrances:** `C_2^hyb = 45`, `C_3^hyb = 79`, and
  `2.617178 < sqrt(1 + 10 delta) < 2.617179`.

## What is not checked

The script certifies all analytic constants, rational inequalities, and
discrete lattice counts; the universal orbit theorem follows from the
written proof consuming `L13564(a)`, `L13555(a)`, and `L591(A.1)`.
