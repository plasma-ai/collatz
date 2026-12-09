---
name: theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/evidence
desc: |
  Exact Fraction and 100-dps mpmath.iv verification suite for L13709: tilted
  shell thresholds (Delta_(2,L), Delta_(20,L), bar_pi_L, p_c, 1/log_2(10/3),
  3x - 1 floor), exact j-averaged lift identity = 1 at L = 7, exhaustive L = 14
  shell audit across 3x + 1, 3x - 1, and 3x + 5, basin-minimum congruence,
  fertile odd parent bounds for e in [2, 7] and [2, 13], Zone-4 slope check,
  and Cramer-Lundberg martingale exponent 1.
tags: []
sources: []
created: 2026-12-08T14:34:51Z
updated: 2026-12-08T21:50:00Z
---

# theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/evidence

[[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_index|..]]

[[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/evidence/main.py|main.py]]: Verification driver for L13709.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/evidence/main.py --quick
```

Exit status 0 means every check passed. Both `--quick` and default mode finish
in under three seconds using pure Python `Fraction` and 100-dps `mpmath.iv`.

**What is checked.**

1. **100-dps interval-arithmetic thresholds.** Certifies the downward-truncated
   displays $\eta = 0.050044472811669\dots$,
   $2\eta - (1 - \nu) = 0.0219245066151\dots$,
   $20\eta - 1 = 0.0008894562333\dots$,
   $\bar\pi_{\mathrm{crit}} = 0.5292389043\dots$,
   $p_c = 0.5662380382\dots$, the nontrivial cycle lower bound
   $1/\log_2(10/3) = 0.5757166\dots > p_c$, the Zone-4 slope inequality
   $21/11 > (\alpha - 1)/(2 - \alpha)$, and the $3x - 1$ lower floor
   $\log_2(1 - p) + 19\log_2(2p) = 4.93744189\dots$, plus the Cramér–Lundberg
   martingale identity $\frac{1}{2}(3/2)^1 + \frac{1}{2}(1/2)^1 = 1$.
2. **Basin-minimum congruence, twin-map controls, and fertile parent ranges.**
   Checks the exact cycle count formula $1 + \lfloor (B_0 + 1)/4 \rfloor$ for
   $B_0 = 1..99$, confirms the $3x + 5$ witness $m_Z = 3 < 19 = \min(Z)$ for
   the cycle $\{19, 31, 49, 76, 38\}$, and verifies for every fertile
   $a \le 500$ that $e \in [2, 7]$ yields $\ge 2$ fertile odd parents
   $a \le p_a < 43 a$ (with connecting peak $\le 128 a$) and $e \in [2, 13]$
   yields $\ge 4$ fertile odd parents $a \le p_a < 2731 a$ (peak $\le 8192 a$).
3. **Exact $j$-averaged lift identity ($L = 7$).** Computes the exact rational
   average $\frac{1}{2^L}\sum_{j=0}^{2^L - 1} 2^{L \Delta_{2, L}^{(j)}}$ in
   `Fraction` arithmetic at $L = 7$, verifying exact equality to `Fraction(1, 1)`.
4. **Exhaustive $L = 14$ dyadic-shell audit across $3x + 1$, $3x - 1$, $3x + 5$.**
   Verifies Clause (d1)'s survivor bound and Clause (d3)'s Jensen parity-bias
   inequality across all $2^{14} = 16{,}384$ starts in $[2^{14}, 2^{15})$, and
   confirms $\Delta_{20, 14} < 0$ for $3x + 1$ versus
   $\Delta_{20, 14} \ge 4.93744189\dots$ for $3x - 1$ and $\Delta_{20, 14} > 0$
   for $3x + 5$.

**What the run cannot show.** The script verifies the exact analytic constants,
algebraic identities, and finite-$L$ shell audits; it does not establish any
unconditional asymptotic bound on $\Delta_{k, L}$, $\bar\pi_L$, or $E(X, B)$.
