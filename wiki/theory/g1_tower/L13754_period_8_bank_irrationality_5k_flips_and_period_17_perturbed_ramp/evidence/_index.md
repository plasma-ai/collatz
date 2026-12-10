---
name: theory/g1_tower/L13754_period_8_bank_irrationality_5k_flips_and_period_17_perturbed_ramp/evidence
desc: |
  Zero-assert exact integer, Fraction, and 256-bit flint.arb verification for
  L13754: VW windows, period 1..8 and 1..17 determinant margins and finite
  cylinders, G_Q Hankels, 5^k-flip margin, affine-block balance, direct stride
  p <= 5 filters, 126 oriented pairs, 512 nine-pair gcds, 36,096-bit 3/5/9-pair
  traces, 8-triple 4-hop filter, plateaus, and six hostile cycle controls.
tags: []
sources: []
created: 2026-12-10T01:21:08Z
updated: 2026-12-10T01:21:08Z
---

# theory/g1_tower/L13754_period_8_bank_irrationality_5k_flips_and_period_17_perturbed_ramp/evidence

[[theory/g1_tower/L13754_period_8_bank_irrationality_5k_flips_and_period_17_perturbed_ramp/_index|..]]

[[theory/g1_tower/L13754_period_8_bank_irrationality_5k_flips_and_period_17_perturbed_ramp/evidence/main.py|main.py]]: Verification driver for L13754.

***

The verification driver [main.py](main.py) runs pure exact integer, `Fraction`,
and 256-bit `flint.arb` ball arithmetic (zero bare `assert`s, zero uncertified
floats) to check:

1. **Clause (a1)–(a2) — Complementary-pair projection and VW arity window:**
   checks exact pair tolls, projection identity, reciprocal symmetry, shift
   valuation $v_2(D_j^{[h]}/D_j) = h(6j + 1)$, mod-$Q^{p^2\mathbb{Z}}$
   inequivalence for $1 \le p \le 8$, 256-bit `flint.arb` verification of
   $\gamma < 1/18 < \Gamma_4$, $1 + \theta(4, 0, \gamma) + 1/4 < 16$, and exact
   arity cutoff $m = 9$ vs $m = 10$.
2. **Clause (a3) — Paired periods $1 \le p \le 8$ determinants and one-cut
   obstruction:** certifies $F_p(1/4) > 1/40$ ($1 \le p \le 8$),
   $F_8(1/4) > 127/4800$, $F_9(1/4) < 0$, and $F'_9(1/4) < 0$ in 256-bit
   `flint.arb`; verifies exact $n = 4$ finite cylinder determinants and local
   divisor floors for $p = 1..9$, arbitrary non-indicator period-$3, 5, 8$
   words with odd denominators $v \in \{1, 3, 5\}$ and negative lifts, exact
   $2 \times 2$ short Hankel tables, and exact one-cut $v_3(N_n)$ for
   $n = 1..19$.
3. **Clause (a4)–(a6) — $G_Q$ Hankels, $5^k$-flip margin, and affine-block
   balance:** checks exact $v_2(H)$ and $v_3(H)$ of coefficient Hankels across
   $e = 0..3, r = 1..5$ for Thue–Morse, alternating, and constant signs;
   certifies $3/16 - 2\alpha/25 > 0.0607029999$ in 256-bit `flint.arb`; and
   checks single-hop affine-block projections and the rotation counterexample
   $W_2 = 50 \ne 36$.
4. **Clause (b1)–(b2) — Perturbed ramp direct stride and period $\le 17$
   two-prime determinants:** certifies $2^{1584962} < 3^{10^6} < 2^{1584963}$
   and 256-bit margins for direct $p = 4$ vs $p = 5$, binary $p \le 8$ vs
   $p = 9$, and two-prime $p \le 17$ vs $p = 18$ at pinned $x = 1/2$; checks
   `direct(p, 3, 12)` for $p = 1..5$, exact $n = 2$ certified table
   `[488, 165, 1, 49]`, `[593, 166, 1, 43]`, `[702, 168, 1, 38]`, $n = 4$
   determinants with Gauss rounding, and convergence of local bounds at
   $p = 17$.
5. **Clause (b3)–(b5) — Balanced pairs, $512$-word $9$-pair gcd, $3$-hop and
   $4$-hop filters:** checks all $126$ oriented prefixes ($k = 1..6$),
   $18 - 58\sigma > 8$, the exhaustive $512$-word $9$-pair gcd (`511 -> 1`,
   `1 -> 5` at `010101010`), $m = -12$ residues, $5$-pair Thue–Morse Bézout,
   exact $36{,}096$-bit popcount cone reduction (`18,047` bits) with $3$-hop,
   $5$-pair, and $9$-pair traces, and all $8$ initial triples of the $4$-hop
   filter (`[130, 129, 130, 130, 129, 129, 130, 129]`).
6. **Clause (b7) and hostile controls — Plateaus and six rational cycles:**
   verifies `sqrt` ($N = 5341$, $1320$ bits) and `log` ($N = 6855$, $3393$
   bits) plateau certificates, plus all six hostile cycle controls (`-5`,
   `-17`, `23/5`, `187/5`, `3811/29`, and `L13737`'s $12$-gap $1217$-letter
   prefix and first-hop gain $63$).

## What the run cannot show

Finite cylinder checks confirm the algebraic identities, exact divisor floors,
and analytic margins that feed the infinite proofs on [the proof page](../_proof.md),
but do not substitute for the asymptotic proofs or the imported
Väänänen–Wallisser (1989) SATZ. In `--quick` mode, the $n = 4$ perturbed-ramp
determinant sweep and $36{,}096$-bit popcount Euclidean reduction run on
reduced parameters while retaining all 256-bit margin certifications, the full
$512$-word $9$-pair gcd check, all $8$ four-hop triples, and all six hostile
controls.

Run from the repository root (full mode under ten seconds; `--quick` under two
seconds):

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13754_period_8_bank_irrationality_5k_flips_and_period_17_perturbed_ramp/evidence/main.py
```
