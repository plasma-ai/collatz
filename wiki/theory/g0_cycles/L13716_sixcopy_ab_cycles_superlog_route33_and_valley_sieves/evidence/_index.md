---
name: theory/g0_cycles/L13716_sixcopy_ab_cycles_superlog_route33_and_valley_sieves/evidence
desc: |
  Exact integer, Fraction, and 400-dps mpmath.iv verification suite for L13716:
  single-congruence Holder and six-piece floors, exact spread <= 4 integer gate,
  six-copy exponent arithmetic (< 5461/25000 and 0.899165686044 < 9/10), Route 33
  digits, v_3 <= 6, simplex-covering bound, s = 30, t = 60 balanced Sturmian
  rational cycle, exact h = 51/13 rational valley, and live Farey certifications
  of the 99-digit and 29-digit period floors.
tags: []
sources: []
created: 2026-12-08T14:34:51Z
updated: 2026-12-08T22:53:40Z
---

# theory/g0_cycles/L13716_sixcopy_ab_cycles_superlog_route33_and_valley_sieves/evidence

[[theory/g0_cycles/L13716_sixcopy_ab_cycles_superlog_route33_and_valley_sieves/_index|..]]

[[theory/g0_cycles/L13716_sixcopy_ab_cycles_superlog_route33_and_valley_sieves/evidence/main.py|main.py]]: Exact-integer and flint.arb verification driver for L13716.

***

Run from the repository root:

```sh
uv run --no-sync python \
    wiki/theory/g0_cycles/L13716_sixcopy_ab_cycles_superlog_route33_and_valley_sieves/evidence/main.py --quick
```

Exit status 0 means every check passed. Both `--quick` and default mode finish
in under three seconds using pure Python `int`, `Fraction`, and 400-dps
`mpmath.iv`.

**What is checked.**

1. **Clause (a) Hölder floors and spread-$\le 4$ integer gate.** Certifies
   $d/(2 - d) = 0.446889479201...$, $3 d / 4 = 0.463293311920...$, the exact
   spread-$\le 4$ exponent $0.425481671552... < 213/500$, and the exact integer
   gate $(16181^4 \cdot 24143)^{250} < 3^{639} \cdot 10000^{1250}$.
2. **Clause (b) six-copy `{110, 10}` exponent algebra.** Verifies
   $(78061/10000)^6 \ge 3 (13/2)^6$, the certified exponent inequality
   $2\delta + \frac{6}{5}(\frac{1}{6}\log_2(5095/2) - (\frac{1}{\alpha} - \delta)\log_2(13/2)) < 5461/25000$
   in 400-dps `mpmath.iv`, exact rational product
   $(5461/25000)(41163051/10^7) = 224791421511/250000000000 < 9/10$, and
   $(5461/25000)(25/6) = 5461/6000$.
3. **Clause (c) Route 33 digits, $3$-adic gap, simplex covering, and balanced
   Sturmian control.** Derives the five climb digits
   $\{7395, 7907, 8483, 9131, 9860\}$ and two descent digits $\{3, 4\}$
   directly from shortcut iteration of $A^4 B$ and $A B$, verifies
   $v_3(f_i - f_j) \le 6$ for all pairs, checks
   $\binom{12 d^2 + 6 d - 1}{3 d - 1} \le (20 d)^{3 d}$ for $d = 2..40$, and
   verifies Clause (c2) on an explicit balanced $s = 30, t = 60$ Sturmian
   rational cycle.
4. **Clauses (d)–(e) rational valley `51/13` and live exact Farey period
   floors.** Verifies that $h = 51/13$ ($x = 319/13$, $s = 1, t = 2$) is an
   exact Route 33 rational valley (including the factor-$q$ congruence
   $19683 \cdot 51 + 13 \cdot 8483 \equiv 0 \pmod{16384}$), and runs exact
   determinant-$1$ Farey walks directly on 400-dps `mpmath.iv` enclosures of
   $\alpha = \log_2 3$ reproducing both the exact 99-digit Route 33 period floor
   $K \ge 911103872450681792581904018794276516086007868645731660155183922765510884785143299405304437390578757$
   (from $\eta < 6/2^{332}$) and the exact 29-digit `{110, 10}` period floor
   $K \ge 11322003431549588082278945047$ (from $\eta < 41/10^{30}$), plus the
   $247\text{T}$ swap inequality.

**What the run cannot show.** To keep the default verification suite under
three seconds, this script does not re-execute the heavy finite-search
certificates: the $681{,}408$-state six-copy Perron iteration (`143`/`147`
iterations), the full `332`-bit (`347,218,033` coarse pairs) and `347`-bit
Route 33 valley CRT sieves, or the `138`-bit (`521,617,981` coarse hits)
`{110, 10}` minimum sieve (independently live-replayed in `~9.5` minutes under
`python3 -O` during verification).
