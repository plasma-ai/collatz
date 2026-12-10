---
name: theory/g2_divergence/L13752_period_5_determinant_arbitrary_jitter_and_positive_cone/evidence
desc: |
  Zero-assert 256-bit flint.arb and exact integer/Fraction verification for
  L13752 covering analytic margins (kappa_5, K(5,1,1/2), K(5,1,x_*),
  period-6 barrier), exact Bareiss determinants on the 15,963-bit lift
  (floor 49) and D = 7 formal-history lift (floor 92), X_6 - X_5, 4-cut
  forms, mod-11 half-rung counterexample, 6-col Pade collapse, filter
  (128,-360,243), positive-cone HNF threshold, golden phase-0 minima, and
  5 cycle controls.
tags: []
sources: []
created: 2026-12-10T01:25:00Z
updated: 2026-12-10T01:25:00Z
---

# theory/g2_divergence/L13752_period_5_determinant_arbitrary_jitter_and_positive_cone/evidence

[[theory/g2_divergence/L13752_period_5_determinant_arbitrary_jitter_and_positive_cone/_index|..]]

[[theory/g2_divergence/L13752_period_5_determinant_arbitrary_jitter_and_positive_cone/evidence/main.py|main.py]]: Verification driver for L13752.

***

The verification driver [main.py](main.py) runs 256-bit `flint.arb` ball
arithmetic and exact integer/`Fraction` computations (zero bare `assert`s,
zero uncertified float comparisons) to verify:

1. **Clause (a1)–(a2) — Analytic margins, cyclotomic counting, and period-$6$
   barrier:** certifies $3/4 < \alpha < 19/25$,
   $K(5, 1, 1/2) = (1160 - 1501\alpha)/216 = 0.124601200243674... > 481/5400$,
   $x_* = 0.413833457483886...$, $K(5, 1, x_*) = 0.149711444515221...$,
   $\kappa_5 = (2599 - 3236\alpha)/594 = 0.262936099324942... > 3491/14850 > 1/5$,
   $-K_{\mathrm{v}}(6, 1, 0) = (586\alpha - 399)/78 = 0.555949695740930... > 0$,
   the $R_0 \ge 7$ upper bound $< -821/1584 < 0$ with
   $24(1 + 2 r)(1 + 2 s) \ge 936 > 792$, $3\alpha > A$, $1 < I_e/3^{3 e + 1} < 7$
   for $1 \le e \le 20$ ($I_1 = 119$), and the exact three-color cyclotomic
   summation identity for $1 \le n \le 40$, $1 \le d \le 20$.
2. **Clause (a3)–(a4) — Finite period-$5$ determinant certificates, four-cut
   forms, $X_6 - X_5$, half-rung mod-$11$ counterexample, and $6$-column Padé
   collapse:** replays the exact integer lifts and runs exact Bareiss
   elimination, unit lower-triangular valuation assignment bounds, uniform
   inverse-Vandermonde sign checks, $C_{n, 5} \mid T$, four-cut positive linear
   forms, shifted $6$-column $\det = 0$, first-pair filter $(128, -360, 243)$,
   and $\mathbb{Z}[1/5]$ varying-denominator lifts on the $15{,}963$-bit
   $n = 12, D = 16$ lift (floor $49$), the $D = 7, n = 12$ formal-history lift
   (floor $92$), and smaller $(6, 9), (9, 9), (12, 10)$ cases; verifies
   $Z = X_6 - X_5$ ($2^{22} 3^4 \mid Z$, $G < 351$) and the exact mod-$11$
   half-rung matrices ($\det \equiv 0$ vs. $1 \pmod{11}$) for both $q = 1$ and
   $q = 5^{5(T+1)}$.
3. **Clause (b1)–(b3) — Aperiodic wide-window bounds, extra-zero &
   repeated-block lifts, exact positive-cone HNF threshold, golden phase-zero
   minima, and native cycle controls:** certifies the wide-window parameter
   $\gamma \le 59/1000$ at $C = 1$ and explicit aperiodic family depth-$1$ pd
   divergence from $S_0 = 100$ ($d_0 = 39$); replays the $z_\sigma = 1$
   extra-zero family ($C_{5, 5} \mid \det > 0$) and the `10, 110, 10, (110)^96`
   repeated-block lift ($8^{96} \mid X + 5 q$); verifies the exact HNF
   positive-cone threshold (Eq. (10)) and floor-count identity on both
   $v_2(r_N) = 0$ and $v_2(r_N) \ge 1$ lattices; certifies all four exact
   golden phase-zero shortest vectors, Fibonacci stride defects
   $\{7, 8\}, \{12, 13\}, \{20, 21\}$, Gauss reductions through $J = 89$ with
   moving-anchor bounds, and all five native cycle controls
   $(-5, -17, 23/5, 187/5, 3811/29)$.

## What the run cannot show

The asymptotic $n \to \infty$ exclusions of Clauses (a2), (b1), (b2), and the
all-$d$ moving-anchor bound of Clause (b3) are proved analytically on
[the proof page](../_proof.md); the finite checks here verify the exact
constants, identities, finite certificates, and negative controls.

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13752_period_5_determinant_arbitrary_jitter_and_positive_cone/evidence/main.py
```

Default mode completes in about fifteen seconds; pass `--quick` for a reduced
run (skipping the $n = 12$ Bareiss determinants and $J = 55, 89$ Gauss sweeps)
completing in under two seconds.
