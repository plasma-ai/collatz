---
name: theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/evidence
desc: |
  Exact integer, Fraction, and 150-dps mpmath.iv verification suite for L13714:
  exact strip entropy Lambda_all(S) and ceiling 3.836306920030330..., 28-digit
  binary crossing check, C = 21 and terminal 2^248764 inequalities, exact
  Farey bracket for u < 137,528,045,312, deterministic backward signed-difference
  recurrence check, and small-z direct exclusion sweep.
tags: []
sources: []
created: 2026-12-08T14:54:12Z
updated: 2026-12-08T15:11:51Z
---

# theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/evidence

[[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|..]]

[[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python \
    wiki/theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/evidence/main.py --quick
```

Exit status 0 means every check passed. Both `--quick` and default mode finish
in under two seconds using pure Python `int`, `Fraction`, and 150-dps
`mpmath.iv`.

**What is checked.**

1. **Clause (a) exact strip entropy and ceiling.** Certifies
   $S_{\mathrm{crit}}^{\mathrm{all}} = 2^{p + \theta/(2 p)} = 3.836306920030330... < 3.836307$
   and $\Lambda_{\mathrm{all}}(S) = p(1 + \log_2 S - 1 - p)$ at
   $S = 3.83, 3.8363, 3.9, 4$ in 150-dps `mpmath.iv`.
2. **Clause (b) $C = 21$ constant and terminal $S > 2^{248764}$ inequality.**
   Verifies $4321288 < 3 \ln 2 \cdot 2^{21}$, $q^{65535} < 2^{24 + 2 \cdot 75477} < 5^{65535}$
   (forcing $q = 1$ for $H < 75477$), and the exact terminal-interval bound
   $(1 + T/\theta) c + (248764 + 1) A < 16,777,214 < 16,777,215$.
3. **Clause (c) deterministic backward signed-difference recurrence.** Tests
   the exact recurrence $v = 2^{m_i}\Delta_{i + 1}, d_i = (v + 1)\bmod 3 - 1, \Delta_i = (v - d_i)/3$
   on synthetic rank-rotated pairs, verifying exact digit recovery and
   $d_i d_{i + 1} \ge 0$ across nonwraps ($m_i = 1$).
4. **Clause (d) exact Farey bracket and small-$z$ direct sweep.** Verifies the
   determinant-$1$ Farey bracket
   $103768467013/65470613321 < \theta < \theta + 1/(3 \cdot 2^{72}\ln 2) < 114208327604/72057431991$
   with denominator sum `137,528,045,312`, confirms $S_* = 268435456/63701235 = 4.213975...$,
   and sweeps all odd $3 \le z < 2^{14}$ verifying none enters a nontrivial
   cycle with $S \le 8$.

**What the run cannot show.** To keep the default verification suite under two
seconds, this script does not re-execute the heavy finite computer
certificates: the `9,797,952`-digit half-GCD continued-fraction certification
through $2^{16,777,216}$, the `57,079`-case full-window signed-difference
scan, the `2,832,622`-candidate final dyadic interval sieve, the
`97,755,747`-candidate all-alphabet CRT join, or the `58`-row binary eightfold
certificate (all independently live-replayed in full in `~9` minutes under
`python3 -O` during verification).
