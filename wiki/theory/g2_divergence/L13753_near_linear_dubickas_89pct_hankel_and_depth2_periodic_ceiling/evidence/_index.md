---
name: theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/evidence
desc: |
  Zero-assert 256-bit flint.arb and exact integer/Fraction verification for
  L13753 covering Hankel gates (dense, sparse, hand, improved-margin),
  20,480 suffix identities, 3,640 pairing-parity words, symbolic radius
  89/1377 and 12 finite witnesses, bounded-bank regular control
  (m_* = 5, J = 20^20), L13737 J_prim = 2^69 and q > 2^98, depth-D census,
  centered macros, quadratic ramp 2-adic series, Evertse expansions, and
  hostile controls.
tags: []
sources: []
created: 2026-12-10T01:25:00Z
updated: 2026-12-10T01:25:00Z
---

# theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/evidence

[[theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/_index|..]]

[[theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/evidence/main.py|main.py]]: Verification driver for L13753.

***

The verification driver [main.py](main.py) runs 256-bit `flint.arb` ball
arithmetic and exact integer/`Fraction` computations (zero bare `assert`s,
zero uncertified float comparisons) to verify:

1. **Clause (a1)–(a2) — Master Hankel gates, fixed-suffix thresholds, and
   exact lifts:** certifies $\tau_H$ and $1 - \tau_H$ for $(2, 3), (3, 4), (5, 7)$
   in 256-bit `flint.arb`; verifies the hand certificate ($Q = 4096, L = 6561,
   D = 6, T = 384, W = 40$), dense gates at $(2, 3, 100, 20)$, $(3, 4, 100, 42)$,
   $(5, 7, 100, 35)$, root-removal control $(8 z - 9)(z + 1)$, strict lattice
   boundary $8^{4 - i} 9^i$, lifted prefixes ($M = 100, a \in \{5, 6, 10, 12\}$,
   $q_* \in \{1, 5\}$, minors of orders $2..5$ and squared Hadamard), literal
   macros for $(2, 3), (3, 4), (5, 7)$, order-$2$ controls on $455$ and
   $6371/5$, and all $20{,}480$ binary suffix identities for $1 \le M \le 10$
   plus unique mod-$512$ lifts on $q_* \in \{1, 5\}$.
2. **Clause (a3) — Near-linear $9/8$ exceedance window, improved margin,
   pairing parity, and symbolic radius obstruction:** certifies $P(8/9)$,
   $B_D = 0.062469253571215...$, and $89/1377 = 0.064633260711692... < 7/100$;
   verifies the sparse lag-$p$ gates, sparse row witness across periods
   $1, 2, 4, 8$, improved-margin dense gate and explicit $N > 2^{36}$ onset
   over $N = 2^{37} \dots 2^{1000}$ (confirming $M \ge 16$ and
   $M < (4/9)\log_2 N$); exhaustively checks the pairing-parity lemma across
   all $3{,}640$ admissible binary words of length $\le 16$ avoiding $+---,
   +--+--, +--+-+-$; and constructs all $12$ finite rational $\theta$ power
   witnesses across $\{7/100, 8/100, 9/100, 10/100\}$ plus the $-3/50$ hand
   controls.
3. **Clause (a4) — Bounded-bank regular control, `L13737` $q > 2^{98}$, and
   ESS nondegeneracy:** verifies the $m_* = 5, h = 4, D_* = 25, E_* = 20,
   J = 20^{20}$ bounded-bank regular cycle control with explicit swap collision
   at positions $(5, 8)$ and exact $v_5(1 - A^4) = 1$; certifies in 256-bit
   `flint.arb` that on `L13737(a1)` ($J = 2^{70}$),
   $S = 44{,}198{,}516{,}914{,}259{,}177{,}896{,}450 \equiv 2 \pmod 8$,
   $\gcd(J, S) = 2$, $J_{\mathrm{prim}} = 2^{69}$, and
   $2^{37}(2^{69} - 1) > 246 \cdot 2^{98}$; and verifies the rank-$3$ ESS
   transition nondegeneracy on positive banks in $(10, 256)$.
4. **Clause (b1)–(b5) — Depth-$2$ constants, census, Evertse expansions,
   Väänänen–Wallisser ramps, `L10265` junctions, and hostile controls:**
   certifies all Clause (b) 256-bit `flint.arb` thresholds ($3\log_3 2 - 1$,
   $2 - 3\log_3 2$, $3\log_3 2 - 3/2$, $2\log_3 2 - 1$,
   $(2\log_3 2 - 1)/(1 - \log_3 2) = 0.709511291351454...$,
   $\gamma_2, \mu_2, \mu_2 g_2 = 0.163251507185578... \in (0.16, 0.17)$,
   $\rho = 0.028083784251560...$, $5x + 1$ $\gamma < 5/14 < 3/8$); verifies the
   depth-$D$ word census ($1 \le D \le 5, 1 \le n \le 14$), centered positive
   macro identities ($2 \le D \le 5$), mixed periodic/unrestricted signed
   endpoint expansions and source dominance, quadratic ramp $2$-adic series
   ($2 \le D \le 5$), cubic defect partial sums, aligned `{110, 101}` junction
   exhaustion, sharp two-place differences, near-critical positive rational
   cycles ($t \in \{19, 46, 111, 257\}$), formal tail lower bounds, and eight
   cycle plus $5x + 1$ hostile controls.

## What the run cannot show

The ineffective asymptotic clauses invoking Evertse (1984) Theorem 2 (Clause
(b2)), Väänänen–Wallisser (1989) SATZ (Clause (b4)), and Evertse–Schlickewei–
Schmidt (2002) Theorem 1.1 via `L611` (Clause (a4)(4)) rest on their cited
theorems as documented on [the proof page](../_proof.md); the finite checks
verify the exact constants, algebraic identities, nondegeneracy conditions,
finite gates, and controls.

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/evidence/main.py
```

Both default and `--quick` modes complete in under two seconds.
