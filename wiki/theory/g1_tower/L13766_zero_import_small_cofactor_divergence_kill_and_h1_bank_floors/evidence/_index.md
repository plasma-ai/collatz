---
name: theory/g1_tower/L13766_zero_import_small_cofactor_divergence_kill_and_h1_bank_floors/evidence
desc: |
  Zero-assert exact int, Fraction, and 256-bit flint.arb verification suite
  for L13766 checking all 32,768 direct pair-weight inequalities, true-trough
  determinant signs and polynomial margin identities, small-cofactor
  recurrence constants, mixed H1 bands and L13755(a3) boundary triples near
  d_1 = 10^6, constructive W1-W4 / paired / jitter double hops, and the
  Evertse-free L13748(a) threshold.
tags: []
sources: []
created: 2026-12-10T07:15:48Z
updated: 2026-12-10T07:15:48Z
---

# theory/g1_tower/L13766_zero_import_small_cofactor_divergence_kill_and_h1_bank_floors/evidence

[[theory/g1_tower/L13766_zero_import_small_cofactor_divergence_kill_and_h1_bank_floors/_index|..]]

[[theory/g1_tower/L13766_zero_import_small_cofactor_divergence_kill_and_h1_bank_floors/evidence/main.py|main.py]]: Zero-assert exact verification driver for L13766 covering all clauses and controls.

[[theory/g1_tower/L13766_zero_import_small_cofactor_divergence_kill_and_h1_bank_floors/evidence/pair_cert.py|pair_cert.py]]: Self-contained 32x32 positive-integer pair-weight table and direct 32,768-triple determinant verifier for L13766(a).

***

Run from the repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g1_tower/L13766_zero_import_small_cofactor_divergence_kill_and_h1_bank_floors/evidence/main.py
```

Exit status 0 means every check passed. Default (full) mode finishes in
under five seconds and `--quick` finishes in under two seconds using exact
Python `int`/`Fraction` arithmetic and 256-bit `flint.arb` ball arithmetic
(zero bare `assert`s, zero external data files).

**What is checked.**

1. **True-trough arithmetic, signed determinant, and four exact margins.**
   Replays true-trough complete runs across $x \in [3, 40003)$ ($x \equiv 3 \pmod 4$;
   $[3, 4003)$ in `--quick`), confirming $0 < c < 2^S$, $f \in [1/4, 2)$,
   $\operatorname{sign}(D) = \operatorname{sign}(\rho_0 - \rho_1)$, exact
   $2^{\min(L_0, L_1)} \mid D$, the exact $D = 0$ witness $195 \to 55 \to 47$,
   and all four unnormalized margin polynomial identities at all $2^{11} = 2{,}048$
   Boolean evaluation points.
2. **Clause `(a)` — Direct 32,768-triple `1.46` pair certificate and orbit
   controls.** Calls `pair_cert.verify_pair_certificate()` validating all
   $1{,}024$ entries of `PAIR_WEIGHTS` as positive `int`s, checking all
   clock/restart guards and all $32{,}768$ bin triples ($5{,}042$ determinant
   cuts), plus empirical stress checks on finite Collatz orbit segments
   (including depth-one starts, `1 -> 1`, and $2^{500} - 1$).
3. **Clause `(b)` — Small-cofactor recurrence and divergence exclusions.**
   Verifies all four branch constants and $B(A) \le q(A)^2$ at
   $A \in \{1/50, 1/10, 1/4\}$, exact $B(A) = 1$ cutoff
   $A_* \in (0.022957, 0.022958)$, depth-one floor $\alpha(5) > 1/2$, and
   both monotone-depth margins at $A = 1/4$.
4. **Clauses `(c1)`–`(c3)` — Mixed `H1` bands, `L13755(a3)` `> 23%` floor,
   and `L13748(d)` drift.** Checks all $8$ affine corners in 256-bit `arb`
   for both `H1` clock bands `(1/20, 1/10)` and `(1/5, 1/200)` and for the
   `23/77` cofactor box of `L13755(a3)`, verifies all exact integer boundary
   triples near $d_1 = 10^6$ for both guarded ($j = 2$) and unguarded ($j = 1$)
   schedules (smallest realized $d_1 = 1{,}000{,}001$ from $d_0 = 952{,}381$),
   and verifies the elementary `L13748(d)` drift guards.
5. **Clause `(c4)` — Constructive `W1`–`W4`, paired-orientation, and jitter
   ramp double hops.** Checks the algebraic bounds and constructs exact
   positive odd integer two-hop followers replayed step-by-step under $T$
   across `W1`, `W2`, all three `W3` step patterns, `W4` (at $d_0 = 1000$),
   and all $32$ paired-orientation and perturbed jitter-ramp bit combinations.
6. **Clause `(c5)` — Evertse-free `L13748(a)` prescribed-drift exclusion.**
   Checks the exact integer shell-count bounds $5^{40} < 2^{55} 3^{24}$ and
   $3^{24} < 2^{39}$ and certifies the critical threshold
   $2 - \beta(5/(2\theta) - 1) \in (1.6622868846, 1.6622868847)$ in 256-bit
   `arb`.

**What the run cannot show.** Universal quantification over arbitrary
unbounded orbits, all $n$, and all infinite tapes rests on
[the proof page](../_proof.md).
