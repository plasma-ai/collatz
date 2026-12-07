---
name: theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions
desc: |
  Unified fixed-point 2-adic series identity and quadratic aperiodic
  exclusion with explicit linear-in-length height floors for general
  expanding two-block Collatz pairs satisfying phi * L_a > O_a log_2 3,
  via L13592. Supplies the first proved aperiodic exclusions for L1206
  and covers L9960 and L9400 simultaneously in both minority directions.
tags: []
sources: []
id: L13593
statement: |
  T is the shortcut map on Z and Z_2: T(x) = x/2 for even x and
  T(x) = (3x + 1)/2 for odd x. Let B_0, B_1 in {0, 1}^+ be nonempty
  shortcut-T parity words of lengths L_a >= 1 and odd counts O_a >= 1
  (a in {0, 1}), with affine block maps
  B_a(x) = (3^(O_a) x + C_a) / 2^(L_a), D_a = 3^(O_a) - 2^(L_a) > 0,
  r_a = 2^(L_a) / 3^(O_a) in (0, 1), and distinct fixed points
  x^*_a = -C_a / D_a in Q (x^*_0 != x^*_1). For any choice sequence
  c = (a_0, a_1, ...) in {0, 1}^N, let x(c) in Z_2 be the unique 2-adic
  integer with shortcut-T parity word B_(a_0) B_(a_1) ... .
  (a) UNIFIED FIXED-POINT 2-ADIC SERIES IDENTITY: if c has infinitely
  many ones at 0 <= I_0 < I_1 < ..., then in Q_2,
  x(c) = x^*_0 - (1 - r_1)(x^*_0 - x^*_1) sum_(k>=0) r_0^(I_k - k) r_1^k.
  (b) UNIFIED QUADRATIC APERIODIC EXCLUSION: put phi = (1 + sqrt(5))/2
  and suppose phi * L_0 > O_0 log_2 3. If {i >= 0 : a_i = 1} agrees,
  outside a finite set, with {A j(j - 1)/2 + B j + C_0 : j >= j_0} for
  integers A >= 1, B, C_0, j_0, then x(c) is not in Q (so no rational
  with odd denominator, and in particular no integer of either sign,
  has a shortcut-T parity word ending with any tail of B_(a_0) B_(a_1)
  ...). Moreover, for every integers p >= s >= 1 with
  ((p^2 + 2 p s) L_0 - (p^2 + s^2) O_0 log_2 3) > 0, every reduced
  odd-denominator rational x_0 following the first N blocks of c (bit
  length W_N = sum_(m=0)^(N-1) L_(a_m)) satisfies
  log_2 H(x_0) >= (1 - ((p^2 + s^2)/(p^2 + 2 p s)) (O_0 log_2 3 / L_0))
  W_N - O(sqrt(W_N)).
  (c) BOTH DIRECTIONS AND CANONICAL TARGETS: swapping B_0 and B_1 gives
  the symmetric conclusion when {i >= 0 : a_i = 0} is eventually a
  quadratic progression and phi * L_1 > O_1 log_2 3. In particular,
  both minority-block directions are excluded with linear height floors
  at (p, s) = (2, 1) for L1206 (B_0 = (110)^5 10, B_1 = (110)^6 10;
  slopes > 0.359 and > 0.356), L9960 (110, 101; slope > 0.339), and
  L9400 (1110110, 1101110; slope > 0.292).
  Clauses (b) and (c) use L13592. None of the open full two-block
  exclusions L1206, L9960, or L9400 is settled in full here.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13592]
created: 2026-12-07T09:15:13Z
updated: 2026-12-07T09:33:28Z
---

# theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/_proof|_proof]]: Proof of L13593: fixed-point centering recurrence giving the unified
2-adic series identity for expanding two-block pairs, shift past
finite defects reducing eventually quadratic schedules to T_q(u),
application of L13592 for irrationality and linear height floors, and
explicit specialization to L1206, L9960, and L9400.

[[theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/evidence/_index|evidence/]]: Exact integer/Fraction and 256-bit flint.arb verification for L13593:
block maps, fixed points, K_Delta, v_*, L1206 y = 2(x + 5) transform,
the unified 2-adic series identity mod 2^250 in both minority
directions, and certified height-floor slopes for L1206, L9960, and
L9400.

***

**Every expanding two-block Collatz pair with distinct fixed points and
`phi * L_a > O_a log_2 3` excludes all eventually quadratic minority-block
schedules in `Q_2` with an explicit linear-in-length height floor,
supplying the first proved aperiodic exclusions for `L1206` and covering
`L9960` and `L9400` in both directions.**

## Statement

Let `B_0, B_1` be nonempty shortcut-`T` parity words of lengths
`L_a >= 1` and odd counts `O_a >= 1` with expanding affine block maps
`B_a(x) = (3^(O_a) x + C_a) / 2^(L_a)`, `D_a = 3^(O_a) - 2^(L_a) > 0`,
`r_a = 2^(L_a) / 3^(O_a) in (0, 1)`, and distinct fixed points
`x^*_a = -C_a / D_a` (`x^*_0 != x^*_1`). For `c = (a_0, a_1, ...)` in
`{0, 1}^N`, let `x(c) in Z_2` be the unique 2-adic integer with parity
word `B_(a_0) B_(a_1) ...`.

- **(a) Unified fixed-point 2-adic series identity.** If `c` has
  infinitely many ones at `0 <= I_0 < I_1 < ...`, then in `Q_2`,
  `x(c) = x^*_0 - (1 - r_1)(x^*_0 - x^*_1) sum_(k>=0) r_0^(I_k - k) r_1^k`.
- **(b) Unified quadratic aperiodic exclusion.** If
  `phi * L_0 > O_0 log_2 3` (`phi = (1 + sqrt(5))/2`) and
  `{i >= 0 : a_i = 1}` agrees outside a finite set with
  `{A j(j - 1)/2 + B j + C_0 : j >= j_0}` (`A >= 1`), then
  `x(c) not in Q` (excluding every odd-denominator rational and every
  integer of either sign, for `3x + 1` or `3x - 1`), and for every
  `p >= s >= 1` with `(p^2 + 2 p s) L_0 > (p^2 + s^2) O_0 log_2 3`,
  every reduced odd-denominator rational `x_0` following the first `N`
  blocks (bit length `W_N`) obeys
  `log_2 H(x_0) >= (1 - ((p^2 + s^2)/(p^2 + 2 p s)) (O_0 log_2 3 / L_0)) W_N - O(sqrt(W_N))`.
- **(c) Symmetric direction and canonical targets.** Swapping `B_0` and
  `B_1` yields the same conclusion when `{i >= 0 : a_i = 0}` is
  eventually quadratic and `phi * L_1 > O_1 log_2 3`. Both directions
  are excluded at `(p, s) = (2, 1)` for:
  - `L1206` (`(110)^5 10`, `(110)^6 10`): slopes `0.359022... > 0.359`
    and `0.356108... > 0.356`;
  - `L9960` (`110`, `101`): slope `0.339598... > 0.339`;
  - `L9400` (`1110110`, `1101110`): slope `0.292427... > 0.292`.

The complete proof is on [the proof page](_proof.md).

## What it says

Centering the block recurrence at the majority fixed point `x^*_0`
unifies unequal-slope pairs (`L1206`, where `(L_0, O_0) = (17, 11)` and
`(L_1, O_1) = (20, 13)`) and equal-slope pairs (`L9960`, `L9400`) into
one exact 2-adic series identity. On any eventually quadratic minority
schedule, shifting past the finite defect turns that series directly
into `x^*_0 + lambda T_q(u)` with `q = r_0^A`, allowing
[[theory/g2_divergence/L13592_golden_ratio_rectangular_tschakaloff_pade/_index|L13592]]
to certify irrationality and a linear-in-length height floor in one step.

## What it does not give

- **No settlement of `L1206`, `L9960`, or `L9400` in full.** All three
  open exclusions quantify over arbitrary aperiodic choice sequences
  `c in {0, 1}^N`; quadratic schedules form a zero-entropy countable
  family.
- **No exclusion of cubic or non-quadratic polynomial schedules.**
  Polynomial schedules of degree `>= 3` (such as `{j^3}`) do not reduce
  to `T_q(u)`. For positive-entropy single-run exclusions and double-run
  boundary exclusions, see
  [[theory/g2_divergence/L13594_two_block_single_run_and_double_run_exclusions/_index|L13594]].

## What was on file and what is new

[[theory/models_computation/guarded_mod8/L1206_two_block_positive_integrality/_index|L1206 (open)]]
had only eventually periodic block codes excluded;
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/pf_h2_minus_two_block_words/_index|the two-block PF-H2-minus lead]]
noted unfiled working notes for Theorem Q resting on an unproved square
Lemma P. This claim files the first proved aperiodic exclusions for
`L1206` together with explicit linear height floors, and simultaneously
covers both minority directions of
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960 (open)]]
and
[[theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|L9400 (open)]].

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review is
filed under the verification contract, and no Lean declaration covers
the claim.

**Area frame.**
[[theory/g2_divergence/_index|The g2_divergence chapter frames aperiodic exclusions on two-block Collatz languages]].

**Dependency roles.**

- [[theory/g2_divergence/L13592_golden_ratio_rectangular_tschakaloff_pade/_index|L13592 (tier 0) supplies the golden-ratio rectangular Tschakaloff-Pade irrationality and effective finite-precision height floor for `T_q(u)`]],
  consumed in clauses (b) and (c). Clause (a) is self-contained.

**Comparison-only references.** `L1206`, `L9960`, and `L9400` are open
targets instantiated as concrete two-block pairs in clause (c); no proof
step consumes them.

## How to verify

Read [the proof page](_proof.md), then run the exact verification
driver from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/evidence/main.py
```

Both default and `--quick` runs complete in under two seconds and check
the exact block maps, fixed points, `K_Delta`, `v_*`, the `L1206`
`y = 2(x + 5)` transform, the master 2-adic series identity modulo
`2^250` (`2^120` in `--quick`) in both directions, and 256-bit
`flint.arb` height-floor slopes for `L1206`, `L9960`, and `L9400`.

## Roadmap

- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] Extend two-block exclusions beyond quadratic, single-run, and
      double-run schedules toward the full open statements `L1206`,
      `L9960`, and `L9400`
