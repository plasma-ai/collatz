---
name: theory/g0_cycles/L13765_cycle_frontier_upgrades_l8138_2pow53_dual_vector_and_unit_den/evidence
desc: |
  Zero-assert exact integer, Fraction, and 1024-bit flint.arb verification
  suite for L13765 certifying the sharp y >= 2^53 credit cutoff, ballot
  injection and stopped-moment identities, growing-support companion budgets
  at n = 114208327604 (s = 3,426), one-sided mediant DEN floors
  (756.1656 / 1.5889e9 / 1.5928e9) with L328 tail, and (27, 17) Pade-divisor
  and Syracuse negative controls.
tags: []
sources: []
created: 2026-12-10T07:25:39Z
updated: 2026-12-10T07:25:39Z
---

# theory/g0_cycles/L13765_cycle_frontier_upgrades_l8138_2pow53_dual_vector_and_unit_den/evidence

[[theory/g0_cycles/L13765_cycle_frontier_upgrades_l8138_2pow53_dual_vector_and_unit_den/_index|..]]

[[theory/g0_cycles/L13765_cycle_frontier_upgrades_l8138_2pow53_dual_vector_and_unit_den/evidence/main.py|main.py]]: Zero-assert exact integer, Fraction, and 1024-bit flint.arb verification driver for L13765.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g0_cycles/L13765_cycle_frontier_upgrades_l8138_2pow53_dual_vector_and_unit_den/evidence/main.py
```

Exit status 0 means every check passed. Both default and `--quick` modes finish
in under two seconds using exact Python integers, `Fraction`, and 1024-bit
`flint.arb` ball arithmetic.

**What is checked.**

1. **Sharp $y \ge 2^{53}$ threshold and ballot identities (Clause `(a)`).**
   Evaluates the exact rational shell sum plus $t = 5/3$ Chernoff tail at
   $L = 54$ ($2.003545... < 2.01 < 3 \ln 2$, PASS) and $L = 53$
   ($2.101916... > 3 \ln 2$, FAIL negative control), checks exact parity
   bijection and carry maximum through $\ell = 12$, checks the ballot prefix
   barrier and DP injection through $\ell = 14$, and verifies exact first- and
   second-moment stopped-martingale identities in both orientations.
2. **Growing-support dual-vector construction and zero-import cells (Clause `(b)`).**
   Verifies the exact $r$-companion swap identity, pairwise gcd divisibility
   $\gcd(d_i, d_j) \mid (2^{j - i} - 1)$, and LCM product bound across
   $n \in \{13, 18, 24\}$ ($r = 5$, all `64` suffix patterns each); exhaustively
   verifies unique forbidden parity cylinders across `256` exterior/sign
   configurations at $(n, M) = (10, 4)$; checks the non-asymptotic budget at
   $n = 114208327604, K = 72057431991$ ($s = 3426, M = 33335764$, $> 4.3 \times 10^6$
   bits of union-bound slack at $\frac{7}{8} M - r - 5$ free bits and $> 2.4 \times 10^6$
   at $M / 2$); verifies the `t_0 U + L` zero-import cell
   construction; and verifies the exact `1.46` ($x_{\min} \ge 478$) and `L13760`
   `57/40 = 1.425` ($x_{\min} \ge 794$) height-envelope thresholds.
3. **One-sided mediant `DEN` spine and `L328` tail (Clause `(c1)`–`(c2)`).**
   Enumerates every upper mediant record of $\theta = \log_2 3$ up to
   $p_0 \ge 2^{128}$ with certified 1024-bit `flint.arb` signs, verifies that
   `(19457, 12276)` fails `(c1)` at $2^{24}$ while `(20511, 12941)` is the
   first survivor, checks all nine downward-rounded `DEN` floors across
   `H24` (`756.1656 / 26.0651 / 0.0274`), `H68`
   (`1588947345.4667 / 22106563.6773 / 4279.0238`), and `H71`
   (`1592835310.1734 / 22214880.2855 / 4321.0588`), and certifies the `L328`
   tail beyond $2^{128}$.
4. **Matched-cell `(27, 17)` Padé-divisor and Syracuse negative controls (Clause `(c3)`).**
   Computes exact polynomial coefficient contents at Place 2 ($N = 8, (p, q) = (3, 2)$:
   `[5, 5]`) and Place 3 ($N = 9, (p, q) = (2, 5)$: `[7, 14]`), checks the two
   primitive `(27, 17)` words ($q = 5077565$ vs `1015513`) and
   $2^{27} - 3^{17} \equiv 3 \pmod 7$, verifies the single-degree defect
   exception at $(9, 4, 1, 5)$ ($Q_{9, 5, 1}(z) = 6 + 4 z$ nonzero mod `5` at
   $-8$ and $9$), and checks the full-word offset bound $\theta / 3 > 1/2$ and
   the zero-determinant Syracuse control `195 -> 293 -> 55 -> 83 -> 125 -> 47`.

**What the run cannot show.** Asymptotic quantifiers in Clauses `(a2)` and `(b)`,
universal cycle statements in `(c1)`–`(c2)`, and the external premises `L328`
and `L13628` rest on [the proof page](../_proof.md) and the cited claims.
