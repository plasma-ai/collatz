---
name: theory/g2_divergence/L13684_effective_multigap_two_block_floors_and_skolem/evidence
desc: |
  Exact int, Fraction, polynomial GCD, and 256-bit flint.arb
  verification suite (12 checks) for L13684: all six two-block pairs
  and finite-prefix valuation checks, L13653 automatic subsumption,
  bounded-ratio irrationality stress test, reversed-vs-forward L13667
  indexing, and L269(d) separable trace recurrences for c = -1 and c = +5.
tags: []
sources: []
created: 2026-12-08T05:10:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13684_effective_multigap_two_block_floors_and_skolem/evidence

[[theory/g2_divergence/L13684_effective_multigap_two_block_floors_and_skolem/_index|..]]

[[theory/g2_divergence/L13684_effective_multigap_two_block_floors_and_skolem/evidence/main.py|main.py]]: Executable verification suite for `L13684`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/g2_divergence/L13684_effective_multigap_two_block_floors_and_skolem/evidence/main.py

Exit status 0 means all 12 checks passed. Both the default run and
`--quick` complete in under one second using exact Python `int`,
`Fraction`, rational polynomial GCD, and 256-bit `flint.arb` ball
arithmetic. The program reads no external files and writes no files.

**What is checked.**

1. **Six ordered two-block pairs and finite-prefix valuation (6 checks).**
   Computes exact `(O_a, L_a, D_a, x_a*, gamma, kappa_pair)` for `L1206`,
   `L9960`, `L9400`, and their swaps, verifies `v_2(gamma) < L_1`,
   constructs the exact Hensel-lifted finite-prefix seed on schedule
   `I = [0, 2, 5]`, and verifies `Q` odd, `max(|P|, Q) <= kappa_pair H_rat(x_0)`,
   and `v_2(P/Q - S_K) = Q_(K+1)` identically.
2. **Automatic subsumption of `L13653` Condition (1) (1 check).**
   Certifies `ln(9) / (1 + ln 6) < 1` in 256-bit `flint.arb` and
   `log_2 B(3, 4, 1, 1) > 10^150`.
3. **Bounded-ratio irrationality exponent examples and stress test (2 checks).**
   Certifies `1.02^3 > (2/3) log_2 3` (`m = 2`, hyperplane factor `6400`)
   on `L9960`, and tests the `G_min - 1` and `mu_eff` Branch-2 bounds on
   the large-`Lambda` stress case `alpha = 11/10, Lambda = 10, m = 3`.
4. **Reversed vs. forward `L13667` indexing on 1-parameter templates (1 check).**
   Verifies `u(k) = rho(1^k 0^(2k)) - 5 Delta(k)` against both forward
   `a = [48, -46, 13]` and reversed `c = [13, -46, 48]`, plus negative
   control confirming mis-indexed `a` in Group I fails.
5. **Fixed-depth `L269(d)` trace recurrences and squarefree radical reduction (2 checks).**
   Verifies the separable order-10 recurrence for `tr(B_(-1)(2)^n)` and
   certifies via exact rational polynomial GCD that
   `rad(chi_(B_(+5)(2))) = (X - 4)(X - 8)(X^3 - 32)` is separable,
   nonzero at `0`, and annihilates both `tr(B_(+5)(2)^k)` and
   `tr(B_(+5)(2)^k) - 4^k`.

**What the run cannot show.** The provisional statements-only imports
`L13653`, `L13666`, and `L13667` are assumed as hypotheses; this script
verifies the arithmetic, algebraic, and structural steps of the
deduction from them.
