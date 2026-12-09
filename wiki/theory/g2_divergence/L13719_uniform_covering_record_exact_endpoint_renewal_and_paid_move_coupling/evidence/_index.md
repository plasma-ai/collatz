---
name: theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/evidence
desc: |
  Exact rational, 192-bit flint.arb, 140-dps mpmath.iv, and standalone
  zero-float C verification for L13719: live 33,405-kernel degree-79
  covering certificate (c > 0.04824224714425, A < 3.155816165081,
  B > 0.004179872198, B_pin > 0.005573162931), live exact-integer box
  certificate for c < 4933/100000, exact b = 1/2 renewal & CRT checks,
  live 284,842-state Perron + 10,240-cell Frostman + 4-place ternary C
  decoder certificates for (281723/62212, 225/49], and live 438,710,165-node
  exact M_11 search.
tags: []
sources: []
created: 2026-12-08T15:10:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/evidence

[[theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/_index|..]]

[[theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/evidence/main.py|main.py]]: Verification driver for L13719.

***

The verification driver [main.py](main.py) uses exact `int`/`Fraction`
arithmetic, 192-bit `flint.arb` ball arithmetic, 140-dps `mpmath.iv`
interval arithmetic, and three archived standalone zero-float C11
certifiers under `util/` (`perron_carry_cert.c`, `ternary_decoder_cert.c`,
`m11_exact_cert.c`) to verify every finite certificate in L13719 live:

1. **Clause (a):** 192-bit `flint.arb` check of all 17 Padé positivity
   gates, zero-slack surplus check, live 33,405 degree-79 positive-Fourier
   kernel certification and 65,536-cell outward-rounded quadrature proving
   `c > 4824224714425 / 10^14`, `A < 3155816165081 / 10^12`,
   `B > 4179872198 / 10^12`, and `B_pin > 0.005573162931`, plus exact
   integer branch-and-bound box enclosure (`616,885 + 43` boxes) proving
   `c < 4933/100000` across all shifted/shortened quadratic bands.
2. **Clause (b):** Exact `b = 1/2` endpoint renewal arithmetic
   (`4^25 > 3^30`, `3^19 > 8^10`, `q(1 + 1/50) - 1 = 49/5000 > 0`,
   exact $\operatorname{ord}_{3^m}(8) = 2 \cdot 3^{m - 2}$ for
   $m = 3..25$, exact $1/8$ shell integral), central binomial floors
   for $\ell = 0..60$, displaced-binomial ratios $\ge 15/16$, and exact
   reverse-CRT displaced-crossing integrality.
3. **Clause (c):** Live `10,240`-cell Frostman contraction (`beta = 28/125`,
   `11` sweeps, margin `5139249574 > 0`), exact 2263rd-root tilts and live
   `perron_carry_cert.c` (`284,842` states, `731` sweeps, min ratio
   `1000000318 / 10^9`), live `ternary_decoder_cert.c` (`d = 4` ->
   `999663128907`, `d = 5` -> `998692279404`), exact contraction-to-effective
   gates `57049^4 * 999664^2 <= 57040^4 * 10^12` and
   `67500^5 * 998693^2 <= 67465^5 * 10^12`, exact period-49 gate
   `8^49 * 57049^80 * 67500^145 > 100000^225`, and exact Hölder bracket
   `(281723/62212, 225/49]` of width `193273/3048388 < 0.064`.
4. **Clause (d):** Exact integer replay of the 11-move witness reaching
   `M_11 = 3,118,956,667,413,107,126,283`, the 2-move cutoff witness
   `326,629,611,646 -> 3,163,040,831,695,898,967,237 > M_11`, and live
   execution of `m11_exact_cert.c` certifying the exact two-move cutoff
   and all `438,710,165` branch-and-bound nodes with zero exceedances.

## What the run cannot show

The default run replays every finite numerical and combinatorial
certificate live from scratch; `--quick` skips the four multi-second
replays (full 33,405-kernel sweep and the three compiled C certifiers)
while keeping the 17-gate Padé check, Fourier nonnegativity spot checks,
the `c < 4933/100000` box search, Frostman contraction, and all algebraic
and witness checks under three seconds. The analytic transfer proofs
(shell averaging, renewal stopping induction, pinned-bridge lifting, and
Shmerkin 2019 Proposition 6.8 deduction) are verified by reading
[the proof page](../_proof.md).

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/evidence/main.py
```
