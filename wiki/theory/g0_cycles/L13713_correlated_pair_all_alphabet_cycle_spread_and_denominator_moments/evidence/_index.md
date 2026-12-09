---
name: theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/evidence
desc: |
  Exact integer, Fraction, 150-dps mpmath.iv, and Arb verification suite for
  L13713: Lemma 1 signed-autocorrelation block Holder test on {0, 3, 4, 7} at
  h = 6, independent y_0 Wu-Wang / L13505(b) spread gates, 4-witness Gaussian
  PSD obstruction > 806516/10^6, exact d_2..d_6 rational recurrences and
  8-vertex Robert-Sargos box, live Fourier/polynomial supporting-plane gains,
  lag separations, all-period 2.68179/2.68170/2.70 bootstraps, and 8-unit
  scalar barrier; plus --all-heavy replay of B=2048 transfer and 2^24 CF cylinder.
tags: []
sources: []
created: 2026-12-08T14:54:12Z
updated: 2026-12-08T22:53:40Z
---

# theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/evidence

[[theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/_index|..]]

[[theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/evidence/main.py|main.py]]: Exact-integer and flint.arb verification driver for L13713.

***

Run from the repository root:

```sh
uv run --no-sync python \
    wiki/theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/evidence/main.py --quick
```

Exit status 0 means every check passed. `--quick` finishes in under 1 second,
default mode live-verifies all Fourier/polynomial supporting-plane gains, lag
separations, full finite bootstraps, and the 8-unit scalar barrier in under 4
seconds, and `--all-heavy` additionally replays the `B = 2048` clamped-carry
transfer (`Clause (a)`) and the `9,797,952`-digit half-GCD CF cylinder through
$2^{16,777,216}$ (`Clause (d1)`).

**What is checked.**

1. **Clause (a) Lemma 1 signed-autocorrelation block Hölder test on
   $\{0, 3, 4, 7\}$ at $h = 6$ & non-circular $y_0$ spread gates.** Builds the
   exact signed autocorrelation kernel $W$ from the $h = 6$ pair witness on
   $\{0, 3, 4, 7\}$ (confirming $\min W < 0$), verifies
   $\mathbb{E}_\nu[W(X_1 + X_2 + X_3 - X_4 - X_5 - X_6)] \ge b$ across 50
   random probability laws $\nu$ on $\{0, 3, 4, 7\}$, and checks the
   independent first-count lower bound
   $y_0 = (99999/100000)\log 3 / \log(S_0/2)$ against both certified $B = 2048$
   gates: $(1 - r_6) y_0 > 1.0358 > 1$ (`2.8464`) and $> 1.0498 > 1$
   (`2.8419`), $r_{10} + r_6 / 3 < 1$, and $4/r_{10} > 5.1163051$ / `31/6`.
2. **Clause (b) zero-import arbitrary-kernel obstruction `> 806516/10^6 > 25/31`.**
   Evaluates the Gaussian PSD convexity lower bound
   $\frac{w}{\theta}\frac{\log_2 J_* - s\log_2 Z_s}{2 - s}$ across the four
   overlapping rational witnesses `a = 97/100, 89/100, 83/100, 45/100` covering
   $s \in [0, 1]$, certifying $c_{12, r} > 806516/10^6 > 25/31$.
3. **Clause (c) exact moment recurrences and 8-vertex Robert–Sargos box.**
   Verifies $311/194 = 109/68 + 1/6596$, propagates the exact explicit
   recurrence to $d_3^{\mathrm{fin}} = 19735/10088$,
   $d_4^{\mathrm{fin}} = 248231/110968$, $d_5^{\mathrm{fin}} = 3010855/1220648$,
   $d_6^{\mathrm{fin}} = 25958577/9765184$, checks $3503/2159$ and
   $237804/118745$, Weyl-saddle endpoint inequalities at $\tau \in \{39/10, 4\}$,
   and all affine box inequalities of Robert–Sargos Lemma 4 across all 8
   vertices of $[2159/1344, 169/105] \times [0, 1/32] \times [0, 7/32]$.
4. **Clause (d) properly scaled $e_q$, lag separations, supporting-plane gains,
   full finite bootstraps, and 8-unit scalar barrier.** Verifies
   $e_q \le (31/6 + 53/2^{24})/65535 < 79/10^6$, $5170785/10^6 > 31/6 + 53/2^{24}$,
   the $H \in [2^{23}, 2^{24}]$ first-count exclusion, exact lag separations
   $> 1/1000$, all 64 distinct symmetric sums of the 10-step primary weights,
   live $\mathbb{Z}/2^{22}\mathbb{Z}$ Fourier supporting-plane gains ($h = 20, 21$),
   polynomial supporting-plane gains, all four finite bootstraps (`2.68179`,
   `2.68170`, and conditional `2.70` at $H_0 = 2^{23}, 2^{24}$), and the
   zero-import 8-unit scalar barrier (`margin > 1662/100000` for $1 \le h \le 20$).

**What the run cannot show.** Unless `--all-heavy` is passed, the default run
does not re-execute the `B = 2048` clamped-carry matrix transfer (`~35s`) or
the `9,797,952`-digit half-GCD continued-fraction certification through
$2^{16,777,216}$ (`~40s`; both archived in `main.py` and replayed under
`--all-heavy`).
