---
name: theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/evidence
desc: |
  Exact integer, Fraction, and 150-dps mpmath.iv verification suite for L13713:
  exact rational moment fractions (3503/2159, 237804/118745, 311/194 and
  propagated d_3^fin..d_6^fin), Lemma 1.1 signed-autocorrelation block Holder
  checks, Wu-Wang / L13505(b) spread gates, 4-witness Gaussian arbitrary-kernel
  obstruction > 806516/10^6, Robert-Sargos 8-vertex affine box check, and
  all-period 2.68179 bootstrap and lag-separation checks.
tags: []
sources: []
created: 2026-12-08T14:54:12Z
updated: 2026-12-08T15:11:51Z
---

# theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/evidence

[[theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/_index|..]]

[[theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python \
    wiki/theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/evidence/main.py --quick
```

Exit status 0 means every check passed. Both `--quick` and default mode finish
in under two seconds using pure Python `int`, `Fraction`, and 150-dps
`mpmath.iv`.

**What is checked.**

1. **Clause (a) Lemma 1 signed-autocorrelation block Hölder inequality &
   spread gates.** Tests Lemma 1 directly on a signed autocorrelation kernel
   on $\{0, 3, 4, 7\}$ at $h = 6$ across 50 random joint laws, and verifies
   the certified $B = 2048$ Wu–Wang (`2.8464`: $4/r_{10} > 5.1163051$) and
   `L13505(b)` (`2.8419`: $4/r_{10} > 31/6$) gate inequalities.
2. **Clause (b) zero-import arbitrary-kernel obstruction `> 806516/10^6 > 25/31`.**
   Evaluates the Gaussian PSD convexity lower bound
   $\frac{w}{\theta}\frac{\log_2 J_* - s\log_2 Z_s}{2 - s}$ across the four
   overlapping rational witnesses `a = 97/100, 89/100, 83/100, 45/100` covering
   $s \in [0, 1]$, certifying $c_{12, r} > 806516/10^6 > 25/31$.
3. **Clause (c) exact moment identities and 8-vertex Robert–Sargos box.**
   Verifies $311/194 = 109/68 + 1/6596$, $3503/2159 = 274/169 + 441/364871$,
   $237804/118745 = 42(3503/2159 + 1)/55 = 18606/9295 + 18522/20067905$, the
   Weyl-saddle endpoint inequalities at $\tau \in \{39/10, 4\}$, and all
   affine box inequalities of Robert–Sargos Lemma 4 across all 8 vertices of
   $(\sigma, \rho, v) \in [2159/1344, 169/105] \times [0, 1/32] \times [0, 7/32]$.
4. **Clause (d) all-period `2.68179` lag separation and window sums.** Checks
   that all 64 symmetric sums of `(19683, 17496, 15552, 20736, 18432, 16384)`
   are pairwise distinct, verifies $e_q < 79/10^6$, and confirms
   $5170785/10^6 > 31/6 + 53/2^{24}$.

**What the run cannot show.** To keep the default verification suite under two
seconds, this script does not re-execute the `B = 2048` clamped-carry matrix
transfer (`~35s`) or the `9,797,952`-digit half-GCD continued-fraction
certification through $2^{16,777,216}$ (`~40s`; both independently live-replayed
in full in `~78s` under `python3 -O` during verification).
