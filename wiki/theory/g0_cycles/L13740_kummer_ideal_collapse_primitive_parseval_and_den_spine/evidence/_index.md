---
name: theory/g0_cycles/L13740_kummer_ideal_collapse_primitive_parseval_and_den_spine/evidence
desc: |
  Exact integer, FLINT HNF/resultant, and 120-digit/256-bit flint.arb
  verification suite for L13740: 187/5 Kummer ideal collapse and
  pi = 1 + alpha^2 certificate, entropy exponent 1 - h_2(1/theta) > 0.05004
  > 0.01477, p-adic binomial valuation checks across four controls up to
  177337/343, certified 4748-term CF-8228 bound, and all DEN spine thresholds.
tags: []
sources: []
created: 2026-12-09T02:25:31Z
updated: 2026-12-09T02:25:31Z
---

# theory/g0_cycles/L13740_kummer_ideal_collapse_primitive_parseval_and_den_spine/evidence

[[theory/g0_cycles/L13740_kummer_ideal_collapse_primitive_parseval_and_den_spine/_index|..]]

[[theory/g0_cycles/L13740_kummer_ideal_collapse_primitive_parseval_and_den_spine/evidence/main.py|main.py]]: Exact integer, FLINT, and flint.arb verification driver for L13740.

***

Run from the repository root:

```sh
uv run --no-sync python \
    wiki/theory/g0_cycles/L13740_kummer_ideal_collapse_primitive_parseval_and_den_spine/evidence/main.py
```

Exit status 0 means every check passed. Both default and `--quick` modes finish
in under two seconds using exact Python integers, FLINT `fmpz_poly`/`fmpz_mat`,
and certified `flint.arb` ball arithmetic.

**What is checked.**

1. **Kummer ideal collapse and `187/5` witness (Clause `(a)`).** Replays the
   `187/5` cycle in cell `(27, 17)` ($D = 5077565 = 5 \cdot 1015513$, $q = 5$,
   $d = 1015513$), computes exact resultants $\operatorname{Nm}(\beta) = \pm D$,
   $\operatorname{Nm}(1 + \alpha^2) = 5$, and $\operatorname{Nm}(f) = \pm 1015513$,
   checks the exact polynomial identity $(1 + \alpha^2) f = \beta$ in
   $\mathbb{Z}[\alpha]/(\alpha^{17} - 2)$, verifies $\phi(f) \equiv d \pmod D$
   and $\phi(F) \equiv 3^{1 - K} \rho \pmod D$, and confirms via exact FLINT
   Hermite normal forms that $(2^s F, \beta) = (d, \beta) = (f)$ as ideals of
   $\mathbb{Z}[\alpha]$ of index $1015513$.
2. **Primitive Möbius reduction and 256-bit Parseval exponent (Clause `(b)`).**
   Counts all words, primitive words, and closing words in the cells `(5, 3)`
   and `(10, 6)` (confirming exact Möbius primitive counts and that the ten
   cofactor-$5$ words of `(10, 6)` vanish from primitive counts), computes the
   exact Parseval collision sum on `(10, 6)` to verify
   $\sum_{h = 0}^{D - 1} |\widehat{\mu}_{\mathrm{p}}(h)|^2 - 1 \ge D / N_{\mathrm{p}} - 1 > 0$
   there, and
   checks in 256-bit `flint.arb` arithmetic that
   $1 - h_2(1 / \log_2 3) > 0.05004 > 0.014771... = 1 - h_2(4/7)$ and
   $-\log_2(\theta - 1) / \theta < 1/2$.
3. **Binomial germ $p$-adic valuations and recurrence (Clause `(c)`).** Replays
   the exact rational cycles `23/5` (`(5, 3)`), `187/5` (`(27, 17)`), `3811/29`
   (`(65, 41)`), and `177337/343` (`(149, 94)`), verifies $\gcd(a_i, q) = 1$ at
   every odd state, confirms $v_p\binom{x_i}{j} = -j v_p(q) - v_p(j!)$ for all
   $0 \le j \le 25$ (and up to $j = 10$ across all odd states in full mode), and
   verifies the formal power-series identity $G_{i + 1}(z)^{2^{e_i}} = (1 + z) G_i(z)^3$
   through degree $z^{10}$ in exact `Fraction` arithmetic.
4. **Certified CF-$8228$ and 120-digit `DEN` acceptance spine (Clause `(d)`).**
   Certifies all upper convergents and upper semiconvergents of $\log_2 3$
   through `semi(21+1)` in 120-digit `flint.arb` (confirming `semi(7+17) < 2^24 < semi(7+18)`
   and `conv(21) < 2^68 < 2^71 < semi(21+1)`), certifies in 18,000-bit `flint.arb`
   that the first $4748$ partial quotients $a_0, \dots, a_{4747}$ cross $2^{8192}$
   with $\max_{1 \le r \le 4747} a_r = 8228$, and verifies every monotonicity
   condition and every linear, quadratic, and degree-4 threshold (plus the
   $> 29{,}318\times$ and $> 87{,}314\times$ upgrade ratios over the classic
   `(301994, 190537)` minimum $7445.363351...$ and baseline $2500$).

**What the run cannot show.** Universal statements over arbitrary coprime cells
(Clause `(a)`), arbitrary cycle periods (Clause `(c)`), and the analytic
dependencies `L3`, `L328`, `L13505(b)`, and `L13628` rest on
[the proof page](../_proof.md) and the cited claims.
