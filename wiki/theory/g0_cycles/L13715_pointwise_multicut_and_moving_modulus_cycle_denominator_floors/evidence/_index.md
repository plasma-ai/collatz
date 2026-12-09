---
name: theory/g0_cycles/L13715_pointwise_multicut_and_moving_modulus_cycle_denominator_floors/evidence
desc: |
  Exact integer and Fraction verification suite for L13715: tightest binary ratio
  73/64 (001/100 on 0011), mixed 01 <-> 10 (plus 3-block 173/169 boundary
  check) and A V B window-substitution tests (g_* W < 3^(s-1) for s = 2..12),
  exact moving-modulus distributions across cells n = 8..13 plus non-tautological
  ell = 2 (16, 8, 58975) and ell = 9 (72, 36) checks, and the 3-run motif
  obstruction 0^4 (10)^3 (110)^2 (Delta = 63349, rho(w) = 134992, g = 143).
tags: []
sources: []
created: 2026-12-08T14:34:51Z
updated: 2026-12-08T22:53:40Z
---

# theory/g0_cycles/L13715_pointwise_multicut_and_moving_modulus_cycle_denominator_floors/evidence

[[theory/g0_cycles/L13715_pointwise_multicut_and_moving_modulus_cycle_denominator_floors/_index|..]]

[[theory/g0_cycles/L13715_pointwise_multicut_and_moving_modulus_cycle_denominator_floors/evidence/main.py|main.py]]: Exact-integer and rational verification driver for L13715.

***

Run from the repository root:

```sh
uv run --no-sync python \
    wiki/theory/g0_cycles/L13715_pointwise_multicut_and_moving_modulus_cycle_denominator_floors/evidence/main.py --quick
```

Exit status 0 means every check passed. Both `--quick` and default mode finish
in under two seconds using pure Python `int` and `Fraction`.

**What is checked.**

1. **Tightest binary ratio `73/64` and Clause (a) multi-cut block tests.**
   Checks blocks `001` and `100` on period-4 tape `0011` ($q(w) = 73, g_* = W = 1, Q^2 = 64$),
   verifies Clause (a)'s inequality across mixed `01 <-> 10` block tapes and
   $b = 3$ equal-weight block tapes, confirms the 3-block boundary example
   `10001100 | 10001010 | 00011001` ($q(w) = 169 < 256, g_* = 1, W = 159, q g_* W = 26871 > 256$)
   showing why (a1) requires $b = 2$, and checks $(2^{s - k} - 1)(3^k - 2^k) < 3^{s - 1}$
   exhaustively for all $2 \le s \le 12$ and $1 \le k \le s - 1$.
2. **Moving-modulus exact distributions and non-tautological tail checks (Clause (b)).**
   Enumerates all length-$n$, weight-$K$ words for $n = 8..13$ with
   $n/3 \le K \le 2n/3$ and $\Delta = 2^n - 3^K > 0$, plus the full
   $\binom{16}{8} = 12{,}870$-word cell $(n, K, d) = (16, 8, 58975)$ ($\ell = 2$,
   binomial bound $= 11/15 < 1$), verifying that for every divisor $d > 1$ and
   every residue $b \bmod d$,
   $\Pr(\rho(w) \equiv b \pmod d) \le (\sum_{j=0}^\ell \binom{n-\ell}{K-j})/\binom{n}{K} \le (\ell + 1)(16/21)^\ell$;
   also checks $(72, 36, 2^{72} - 3^{36})$ ($\ell = 9$) where the exponential
   bound $10(16/21)^9 < 1$ is strictly nontrivial.
3. **3-run motif obstruction control (Clause (c)).** Computes the exact cycle
   data for `0^4 (10)^3 (110)^2` ($n = 16, K = 7$), confirming
   $\Delta = 63349$, $\rho(w) = 134992$, $g = \gcd(\Delta, \rho(w)) = 143$,
   and $\gcd(143, c) = 1$ for every pairwise closing difference
   $c \in \{15, 37, -17\}$.

**What the run cannot show.** The script verifies exact finite-scale instances
and algebraic inequalities; Clause (c)'s global exception count over all
lengths relies analytically on `L328`, Evertse–Schlickewei (2002), and
Evertse–Schlickewei–Schmidt (2002).
