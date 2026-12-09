---
name: theory/g2_divergence/L13687_kummer_erh_artin_dedekind_suite_and_boundaries/evidence
desc: |
  Exact integer, Fraction, prime-order, convergent-ladder, and
  character-orthogonality verification suite for L13687: Artin A,
  index-2 (3/4)A split, exact Hasse valuation partition (7/24, 7/24,
  1/3, 1/(3*2^k)), single conjugacy class and |C|=1 inclusion-exclusion
  identity, Family III prime densities, L73(vi) unimodular parity
  fence, and exact Parseval / U(y) >= 1 character-sum barrier.
tags: []
sources: []
created: 2026-12-08T05:25:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13687_kummer_erh_artin_dedekind_suite_and_boundaries/evidence

[[theory/g2_divergence/L13687_kummer_erh_artin_dedekind_suite_and_boundaries/_index|..]]

[[theory/g2_divergence/L13687_kummer_erh_artin_dedekind_suite_and_boundaries/evidence/main.py|main.py]]: Executable verification suite for `L13687`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/g2_divergence/L13687_kummer_erh_artin_dedekind_suite_and_boundaries/evidence/main.py

Exit status 0 means every check passed. The default run tests all odd
primes up to `300,000` (about 1–2 seconds under `python -O`); `--quick`
tests primes up to `50,000` (under 0.5 seconds). The program reads no
external files and writes no files.

**What is checked.**

1. **Artin, index-2, and Hasse densities (Clause (b1), (b4)).**
   Computes Artin's constant `A = 0.373955...`, checks `ord_p(2)` over
   all odd primes up to the sieve limit, verifies `p == 7 mod 8` vs.
   `p == 1 mod 8` parity inside `I_2`, checks zero primes
   `p == 5 mod 8` at `v_2(ord_p(2)) = 1`, and confirms empirical
   agreement with `A`, `3A/4 = A/2 + A/4`, and Hasse's exact partition
   `7/24, 7/24, 1/3, 1/24, 1/48`.
2. **Family III conjugacy class, inclusion-exclusion, and prime densities (Clause (b3)).**
   Computes explicit semidirect-product conjugation
   `(x, y; u) * (1, 0; 1) * (x, y; u)^(-1)` across all elements
   `(x, y; u) in (Z/ell^e Z)^2 rtimes (Z/ell^e Z)^x` verifying that
   `C = {(a, 0; 1) : ell nmid a}` is a single conjugacy class of size
   `ell^(e-1)(ell - 1)`, checks the exact `Fraction` inclusion-exclusion
   identity `1/(ell^(2e-1)(ell - 1)) - 1/(ell^(2e)(ell - 1)) = 1/ell^(2e)`,
   checks empirical densities of `P_(ell,e)^(3)` and `P_(ell,e)^(3, not 2)`,
   and verifies the witness `p = 1871 | (3^35 - 2^55)` at `ell = 11`.
3. **`L73(vi)` unimodular parity fence (Clause (c1)).**
   Verifies unimodularity and `(E odd, k even)` recurrence across the
   first 15 partial quotients of `log_2 3`, checks `(19, 12)`
   (`|2^19 - 3^12| = 7153 = 23 * 311`, both in `I_2 \ A_2`), and checks
   `(2|p) = +1` on prime divisors of `2^149 - 3^94`.
4. **Universal `U(y) >= 1` character-orthogonality barrier (Clause (c3)).**
   Checks `B^2 >= 1`, `U(y) >= 1`, and short-window error dominance
   across `phi(D) in {12, 60, 6820, 10^6}`, plus exact brute-force
   Parseval verification over all 8 Dirichlet characters modulo `D = 15`.

**What the run cannot show.** The provisional statements-only imports
`L13655`, `L13639`, and `L13645` are assumed as hypotheses; this script
verifies the algebraic, group-theoretic, empirical, and orthogonality
components of the deduction and its boundaries.
