---
name: theory/g2_divergence/L13625_padic_order_one_mahler_two_block
desc: |
  Zero-import self-contained 2-adic order-1 k-Mahler irrationality
  theorem with no parity condition on P(0) or Q(0) (proving transcendence
  over Q(z) via Parseval on the unit disk and nonvanishing via exact
  2-adic leading valuation). Excludes all base-k missing-digit/Cantor
  fractal languages (Hausdorff dimension arbitrarily close to 1), all
  even-base digit-sum parities, Paperfolding, Period-Doubling, and
  Fredholm on L9960 and L9400, plus balanced-pair words (including
  Thue-Morse) on L1206.
tags: []
sources: []
id: L13625
statement: |
  Let L, O >= 1 be integers with 2^L < 3^O, and put q = 2^L / 3^O in
  (0, 1).
  (a) ZERO-IMPORT 2-ADIC ORDER-1 k-MAHLER IRRATIONALITY: let
  c = (a_n)_(n >= 0) in {0, 1}^N be any non-eventually-periodic binary
  sequence whose generating formal power series f(z) = sum_(n >= 0) a_n z^n
  over Z satisfies an order-1 k-Mahler functional equation (k >= 2 an
  integer) P(z) f(z) = Q(z) f(z^k) + T(z) with P, Q, T in Z[z],
  P != 0, Q != 0, and Q(q^(k^t)) != 0 for all t >= 0 (with no parity
  condition on P(0) or Q(0)). Then the 2-adic sum
  f_2(q) = sum_(n >= 0) a_n q^n in Z_2 is irrational (f_2(q) not in Q).
  (b) EXPLICIT EXCLUSIONS ON L9960, L9400, AND BALANCED-PAIR L1206:
  (i) On L9960 (B_0 = 110, B_1 = 101; q = 8/9) and L9400
  (B_0 = 1110110, B_1 = 1101110; q = 128/243), x(c) not in Q (excluding
  all odd-denominator rationals and all integers of either sign) for
  every sequence c satisfying (a), including: all base-k missing-digit /
  Cantor fractal languages (any k >= 2 and any proper subset
  A subset {0, ..., k - 1} with 0 in A, |A| >= 2, of Hausdorff dimension
  log|A|/log k arbitrarily close to 1); all even-base digit-sum parities
  a_n = s_k(n) mod 2 (k >= 2 even, including Thue-Morse at k = 2);
  Regular Paperfolding; Period-Doubling; and Fredholm powers-of-k
  sequences.
  (ii) On L1206 (B_0 = (110)^5 10, B_1 = (110)^6 10; r_0 = 2^17/3^11,
  r_1 = 2^20/3^13), for every balanced-pair choice sequence
  (a_(2m) + a_(2m + 1) = 1 for all m >= 0) whose even-index subsequence
  (a_(2m)) satisfies (a) at q_bal = r_0 r_1 = 2^37 / 3^24 (in particular
  Thue-Morse), the L1206 2-adic series collapses to
  r_0/(1 - q_bal) + (1 - r_0) sum_(m >= 0) a_(2m) q_bal^m, giving
  x(c) not in Q.
  Completely self-contained with zero corpus or external Mahler-theory
  imports. None of L9960, L9400, or L1206 is settled in full here.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T10:43:42Z
---

# theory/g2_divergence/L13625_padic_order_one_mahler_two_block

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13625_padic_order_one_mahler_two_block/_proof|_proof]]: Proof of L13625: irrationality of f(z) over Q(z), self-contained
Parseval proof of transcendence over Q(z) without external theorems,
auxiliary polynomial construction E(z) with exact 2-adic leading
valuation vs Archimedean height bound (requiring no parity hypothesis on
P(0) or Q(0)), and explicit specialization to Cantor languages,
even-base digit-sum parities, Paperfolding, Period-Doubling, Fredholm,
and balanced-pair L1206.

[[theory/g2_divergence/L13625_padic_order_one_mahler_two_block/evidence/_index|evidence/]]: Exact integer and Fraction verification for L13625: order-1 k-Mahler
identities through degree 200 across all named families, 250-bit 2-adic
balanced-pair collapse of Thue-Morse on L1206, and explicit auxiliary
series E(z) certifying v_2(E(q^(k^h))) = v_2(c_r) + L r k^h on
Thue-Morse and Cantor (3, {0, 2}).

***

**A completely self-contained, zero-import `2`-adic order-1 `k`-Mahler
irrationality theorem with no parity hypothesis on `P(0)` or `Q(0)`,
excluding all base-`k` missing-digit Cantor fractal languages (with
Hausdorff dimension arbitrarily close to `1` and arbitrarily large
factor complexity), all even-base digit-sum parities, Paperfolding,
Period-Doubling, and Fredholm on `L9960` and `L9400`, plus balanced-pair
words on `L1206`.**

## Statement

Let `L, O >= 1` be integers with `2^L < 3^O` and `q = 2^L / 3^O in (0, 1)`.

- **(a) Zero-import `2`-adic order-1 `k`-Mahler irrationality.** Let
  `c = (a_n)_(n >= 0) in {0, 1}^N` be any non-eventually-periodic binary
  sequence whose generating formal power series `f(z) = sum_(n >= 0) a_n z^n`
  over `Z` satisfies an order-1 `k`-Mahler equation (`k >= 2` integer)
  `P(z) f(z) = Q(z) f(z^k) + T(z)` with `P, Q, T in Z[z]`, `P != 0`,
  `Q != 0`, and `Q(q^(k^t)) != 0` for all `t >= 0`. Then
  `f_2(q) = sum_(n >= 0) a_n q^n in Z_2` satisfies `f_2(q) not in Q`.
- **(b) Explicit exclusions on `L9960`, `L9400`, and balanced-pair
  `L1206`.**
  1. On `L9960` (`q = 8/9`) and `L9400` (`q = 128/243`), `x(c) not in Q`
     for every `c` satisfying (a), including:
     - all base-`k` missing-digit / Cantor fractal languages (`k >= 2`,
       proper `A subset {0, ..., k - 1}` with `0 in A`, `|A| >= 2`);
     - all even-base digit-sum parities `a_n = s_k(n) mod 2` (`k >= 2`
       even, including Thue-Morse at `k = 2`);
     - Regular Paperfolding, Period-Doubling, and Fredholm
       powers-of-`k` sequences.
  2. On `L1206` (`r_0 = 2^17 / 3^11`, `r_1 = 2^20 / 3^13`), for every
     balanced-pair choice sequence (`a_(2m) + a_(2m + 1) = 1` for all
     `m >= 0`) whose even-index subsequence `(a_(2m))` satisfies (a) at
     `q_bal = r_0 r_1 = 2^37 / 3^24` (including Thue-Morse),
     `x(c) not in Q`.

The complete proof is on [the proof page](_proof.md).

## What it says

This card proves a complete `2`-adic Mahler irrationality theorem from
first principles, importing neither Nishioka's theorem nor any external
Mahler-function transcendence paper. Transcendence of `f(z)` over `Q(z)`
follows from a self-contained Parseval integral on `|z| = r -> 1^-`
forcing any algebraic `f(z)` satisfying an order-1 Mahler equation with
binary coefficients to be rational, contradicting non-periodicity. An
elementary auxiliary series `E(z) = sum_(j=0)^m A_j(z) f(z)^j` with
vanishing order `r >= (m + 1)(D + 1) - 1` then has exact `2`-adic
valuation `v_2(E(q^(k^h))) = v_2(c_r) + L r k^h` for all large `h`
regardless of `v_2(P(0))` or `v_2(Q(0))` — because the integer
denominators `v_h` only add nonnegative `2`-adic valuation to
`M_h = 3^(O D k^h) v_h^m E_h`. Comparing `2^(v_2(M_h))` against the
Archimedean growth `3^(O(D + d_0 m/(k - 1)) k^h)` forces a contradiction
for large `D = m`. In particular, base-`k` Cantor missing-digit
languages achieve Hausdorff dimension arbitrarily close to `1` and
arbitrarily large linear complexity ratio `p_c(n)/n`, far beyond the
linear-complexity thresholds of
[[theory/g2_divergence/L13623_stammering_and_linear_complexity_two_block/_index|L13623]].

## What it does not give

- **No coverage of arbitrary unequal-slope `L1206` words.** For `L1206`,
  `r_0 != r_1` breaks the simple power series `sum a_n q^n` unless
  paired counts balance (clause (b)(ii)).
- **No coverage of positive-entropy non-Mahler words.** General
  positive-entropy languages for `L9960`, `L9400`, and `L1206` remain
  open.

## Standing

Proved, tier 0: author-recorded by Plasma AI. Zero corpus dependencies
and zero external transcendence imports; every step is proved from
scratch. No independent review is filed under the verification contract,
and no Lean declaration covers the claim.

**Area frame.**
[[theory/g2_divergence/_index|The g2_divergence chapter frames aperiodic exclusions on two-block Collatz languages]].

**Comparison-only references.**
[[theory/g2_divergence/L13623_stammering_and_linear_complexity_two_block/_index|L13623]],
[[theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/_index|L13593]],
[[theory/models_computation/guarded_mod8/L1206_two_block_positive_integrality/_index|L1206]],
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960]],
and
[[theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|L9400]]
are cited for context and target instantiation only; no proof step
consumes them.

## How to verify

Read [the proof page](_proof.md), then run the verification driver from
the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13625_padic_order_one_mahler_two_block/evidence/main.py
```

Both default and `--quick` runs complete in under two seconds using
exact integer and `Fraction` arithmetic (zero floating point), verifying
all order-1 `k`-Mahler functional equations through degree `200` (`100`
in `--quick`), the `250`-bit (`120`-bit in `--quick`) `2`-adic
balanced-pair collapse of Thue-Morse on `L1206`, and explicit auxiliary
series `E(z)` with exact `2`-adic leading valuations on Thue-Morse and
Cantor `(3, {0, 2})`.

## Roadmap

- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] Extend `2`-adic Mahler exclusions to higher-order `k`-Mahler
      equations and general automatic sequences on `L9960` and `L9400`
