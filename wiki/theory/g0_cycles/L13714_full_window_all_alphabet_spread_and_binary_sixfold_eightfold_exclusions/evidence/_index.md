---
name: theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/evidence
desc: |
  Exact integer, Fraction, 150-dps mpmath.iv, and Arb verification suite for
  L13714: exact strip entropy Lambda_all(S) and ceiling 3.836306920030330...,
  28-digit binary crossing check, C = 21 and terminal 2^248764 inequalities,
  rank-average 0.71 K^2 check, two-trajectory backward signed-difference sieve
  test with nonzero nonwrap digits, live 2,832,622-candidate final-interval
  S > 3.836307 certification, exact Farey bracket for u < 137,528,045,312,
  upper-range binary spread inequalities, and small-z direct sweep.
tags: []
sources: []
created: 2026-12-08T14:54:12Z
updated: 2026-12-08T22:53:40Z
---

# theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/evidence

[[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|..]]

[[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/evidence/main.py|main.py]]: Exact-integer and flint.arb verification driver for L13714.

***

Run from the repository root:

```sh
uv run --no-sync python \
    wiki/theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/evidence/main.py --quick
```

Exit status 0 means every check passed. `--quick` finishes in under 1 second,
and default mode additionally live-verifies the 28-digit binary crossing
(`d = 180`), the upper-range binary spread inequalities (`6.38722`, `6.38727`),
and the full `2,832,622`-candidate final dyadic interval sieve
(`S > 3.836307`) in under 3 seconds.

**What is checked.**

1. **Clause (a) exact strip entropy, ceiling, 28-digit binary crossing, and
   residue multiplicity.** Certifies
   $S_{\mathrm{crit}}^{\mathrm{all}} = 2^{p + \theta/(2 p)} = 3.836306920030330\dots < 3.836307$
   and $\Lambda_{\mathrm{all}}(S) = p(1 + \log_2 S - 1 - p)$ at
   $S = 3.83, 3.8363, 3.9, 4$; in default mode also live-certifies the
   28-digit binary crossing $m = 63873322829228203795060653220$ at $d = 180$
   and the exact mod-$3^k$ residue counts at $S = 3.83, 4.5$.
2. **Clause (b) $C = 21$ constant and terminal $S > 2^{248764}$ inequality.**
   Verifies $4321288 < 3 \ln 2 \cdot 2^{21}$, $q^{65535} < 2^{24 + 2 \cdot 75477} < 5^{65535}$
   (forcing $q = 1$ for $H < 75477$), and the exact terminal-interval bound
   $(1 + T/\theta) c + (248764 + 1) A < 16,777,214 < 16,777,215$.
3. **Clause (c) rank-average `0.71 K^2` check, two-trajectory backward
   signed-difference sieve test, and live final-interval `S > 3.836307`
   certification.** Verifies $2^{2^{-16}}(\frac{1}{2\ln 2} + \frac{1}{128}) < 0.73$
   and $\frac{2 \cdot 0.73}{3 \ln 2} < 0.71$; generates 100 pairs of complete
   exact legal rank-rotated trajectories $(Y_i, b_i), (Y'_i, b'_i)$ with shared
   wraps $m_i \in \{1, 2\}$ (including nonzero digits $d_i \in \{-1, +1\}$ at
   nonwrap steps $m_i = 1$), derives $\Delta_i = Y'_i - Y_i$ afterward, confirms
   exact backward recovery and $d_i d_{i + 1} \ge 0$ on all legal nonwraps plus
   rejection of illegal nonwrap flips; verifies the averaged strip bounds at
   $S = 3.83525$; and in default mode live-certifies all `2,832,622` candidates
   of Clause (c3)'s ceiling-breaking final interval `[2^16777215, 2^16777216]`.
4. **Clause (d) exact Farey bracket, upper-range binary bounds, and small-$z$
   direct sweep.** Verifies the determinant-$1$ Farey bracket
   $103768467013/65470613321 < \theta < \theta + 1/(3 \cdot 2^{72}\ln 2) < 114208327604/72057431991$
   (denominator sum `137,528,045,312`), $S_* = 268435456/63701235 = 4.213975...$,
   sweeps all odd $3 \le z < 2^{14}$ verifying escape from $[z, 8 z]$, and in
   default mode live-certifies the $d = 64, D = 2^{20}$ binary bounds
   $S > 6.38722$ ($H \ge 7,873,878$) and $S > 6.38727$ ($H \ge 14,746,735$).

**What the run cannot show.** To keep the default run under 3 seconds, this
script does not re-execute the heavy finite computer certificates: the
`9,797,952`-digit half-GCD continued-fraction certification through
$2^{16,777,216}$, the `57,079`-case full-window signed-difference scan, the
`97,755,747`-candidate all-alphabet CRT join, or the `58`-row binary eightfold
certificate through $2^{83}$.
