---
name: theory/g1_tower/L13743_effective_linear_headroom_and_sharp_return_finiteness/evidence
desc: |
  Zero-assert exact integer, Fraction, and 256-bit flint.arb verification for
  L13743 covering all explicit inversion constants, 10,784 finite mixed
  stretches with 927 clearance checks, source-only boundary families, 4,096
  signed W-hop Evertse bridges, rational equal-bank cycles, W1/W2/W4 theta
  second-difference and inequivalence checks, least 20-hop lifts, and W3
  plateau entry bounds.
tags: []
sources: []
created: 2026-12-10T00:54:00Z
updated: 2026-12-10T00:54:00Z
---

# theory/g1_tower/L13743_effective_linear_headroom_and_sharp_return_finiteness/evidence

[[theory/g1_tower/L13743_effective_linear_headroom_and_sharp_return_finiteness/_index|..]]

[[theory/g1_tower/L13743_effective_linear_headroom_and_sharp_return_finiteness/evidence/main.py|main.py]]: Verification driver for L13743.

***

The verification driver [main.py](main.py) runs exact integer, `Fraction`, and
256-bit `flint.arb` ball arithmetic (with zero bare `assert`s and zero
uncertified floats) to verify:

1. **256-bit `flint.arb` certification of all analytic inequalities:** verifies
   $\beta_0 = (5 - 3\sigma)/2 > 3/25$, $48\ln 3 / (\ln 2)^4 < 300$,
   $\ln 2 \ln 3 < 1$, $2^{48} > 5 \cdot 2^{38} \cdot 54$,
   $300(2 + 48\ln 2)^2 / 2^{48} < 1/2$, $180000(2 + 49\ln 2)^4 < 2^{48}$,
   $2^{-104} + 2^{38}(6 + 104\ln 2)/(2^{104}\ln 2) < 2^{-55}$,
   $4\sigma - 1 < 6$, $19/12 < \sigma < 317/200$, and all three
   Väänänen–Wallisser window inequalities $\gamma_{\mathrm{VW}} < 1/18 < \Gamma_4$,
   $\gamma_{\mathrm{VW}} < 1/300 < \Gamma_{100}$, and
   $\gamma_{\mathrm{VW}} < 3/8 < \Gamma_1$ (both in 256-bit `arb` and by exact
   rational squaring).
2. **Clause (a) — Mixed stretches and source-only boundary families:** checks
   all odd starts $1 \le x < 2048$ (`--quick`: $< 512$) through $35$ shortcut
   steps ($10{,}784$ mixed stretches in full mode, $927$ obeying $2 G \le 3 d'$),
   verifying $2^{G + d'} m' = 3^{d + o} m + C$, $0 < C \le 2^G (3/2)^o$, $C$
   odd, and the exact integer fifth-power gap $E > 2 Z/5$; verifies the
   $m = 1$, odd $d$ family ($1 \le d < 60$) giving $g = d' = 1$,
   $m' = (3^d + 1)/4$; and verifies the $m = 1, g = 3$ large-landing family
   $9^e \equiv -7 \pmod{2^n}$, $d = 2 e$ for $n = 4, \dots, 20$ giving
   $g = 3, d' \ge n - 3$.
3. **Clause (b1) — Signed $W$-hop Evertse bridges and rational counterfamily:**
   for all odd $1 \le x < 2048$ (`--quick`: $< 512$) and $W \in \{1, 2, 3, 4\}$
   ($4{,}096$ full bridges), verifies $Y + \sum(P_i - N_i) = 3^D m_0$ and
   strict dyadic valuation interlacing $A_0 < A_0 + g_0 < \dots < A_W$; checks
   the rational one-hop equal-bank counterfamily $m = (2^d - 1)/(4^d - 3^d)$
   for $d = 1, \dots, 12$ ($x > 0$, odd denominator, parity word $1^d 0^d$,
   $T^{2 d}(x) = x$).
4. **Clause (b2) — `W1`–`W4` theta identities, 20-hop lifts, and `W3` plateaus:**
   checks exact theta second-difference identities
   $t_{j + 2 p} = t_j z_j^2 / q_\theta$ and pairwise
   $q_\theta^\mathbb{Z}$-inequivalence of all $4, 100, 1$ evaluation points for
   `W1`, `W2`, `W4`; decodes and replays bit-by-bit the least positive $20$-hop
   integer lifts for all four schedules `W1`–`W4`; and verifies exact `W3`
   plateau divisibility and entry-to-origin transport bounds for $j = 1, \dots, 9$
   (certifying $\lfloor \log_2 m_0 \rfloor \ge 20678$ at $j = 9$).

## What the run cannot show

The four published theorems (Matveev 2000 Corollary 2.3, Bugeaud–Laurent 1996
Theorem 3, Evertse 1984 Theorem 2, Väänänen–Wallisser 1989 Satz) are consumed
as published imports at their library read status (*claims checked; proofs
unread/unverified*); finite checks verify every specialization constant,
algebraic bridge, boundary control, and finite lift, not the proofs of those
published theorems.

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13743_effective_linear_headroom_and_sharp_return_finiteness/evidence/main.py
```

Expected runtime: under three seconds in full mode; under one second with
`--quick`.
