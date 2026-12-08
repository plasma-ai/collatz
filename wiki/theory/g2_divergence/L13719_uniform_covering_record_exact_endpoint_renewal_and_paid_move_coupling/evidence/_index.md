---
name: theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/evidence
desc: |
  Exact rational and 140-dps mpmath interval verification for L13719:
  covering record conversions (c, A, B, B_pin), exact b = 1/2 endpoint
  renewal arithmetic, Shmerkin bracket (281723/62212, 225/49] width
  < 0.064 and period-49 integer gate, and exact 11-move M_11 and
  2-move cutoff witnesses.
tags: []
sources: []
created: 2026-12-08T15:10:00Z
updated: 2026-12-08T15:10:00Z
---

# theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/evidence

[[theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/_index|..]]

[[theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/evidence/main.py|main.py]]: Verification driver for L13719.

***

The verification driver [main.py](main.py) uses exact `int`/`Fraction`
arithmetic and 140-dps `mpmath.iv` interval arithmetic to verify:

1. **Clause (a):** 140-dps conversions from `c > 0.048242247144` to
   `A = (ln 2)/sqrt(c) < 3.155816165081`, `B = c ln 2 / 8 > 0.004179872198`,
   `B_pin = c_0 ln 2 / 6 > 0.005573123291`, and `(ln 2)^3 / 27 = 0.012334246369...`.
2. **Clause (b):** Exact `b = 1/2` endpoint renewal arithmetic
   (`4^25 > 3^30`, `3^19 > 8^10`, `q(1 + 1/50) - 1 = 49/5000 > 0`,
   exact $\operatorname{ord}_{3^m}(8) = 2 \cdot 3^{m - 2}$ for
   $m = 3..15$), plus central binomial bounds for $\ell = 1..60$.
3. **Clause (c):** Exact rational Hölder lower bound
   `4 + 3*(1 - 4*500/2263)/(4*500/2263 - 28/125) == 281723/62212`,
   exact bracket width `225/49 - 281723/62212 == 193273/3048388 < 64/1000`,
   and exact period-49 integer gate
   `8^49 * 57049^80 * 67500^145 > 100000^225`.
4. **Clause (d):** Exact integer replay of the 11-move witness
   attaining `M_11 = 3,118,956,667,413,107,126,283` and the 2-move
   cutoff witness `326,629,611,646 -> 3,163,040,831,695,898,967,237 > M_11`.

## What the run cannot show

To keep default evidence replay under five seconds, this driver does
not re-run the 33,405 degree-79 positive-Fourier kernels and
65,536-cell quadrature certifying `c > 0.048242247144`, the
284,842-state nonzero-carry Perron iteration (`731` sweeps), the
10,240-cell Frostman contraction, the 4-place ternary C decoder
(`9,139` and `73,112` states), or the exhaustive `438,710,165`-node
zero-float C search proving `M_11`. Those finite certificates were
independently replayed live (including 160-bit GNU MPFR outward
intervals and fresh-source C compilation with `0` warnings) during
development.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/evidence/main.py
```
