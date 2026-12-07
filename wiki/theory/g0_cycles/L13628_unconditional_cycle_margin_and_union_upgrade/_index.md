---
name: theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade
desc: |
  Removes the external 2^68 verification hypothesis from L13496's
  n = ceil(K log_2 3) conclusion via a self-contained mod-2^16 descent
  sieve on 1 <= x < 2^24 and an 8-multiplier 3q-grid absorbing-barrier
  certificate (sum 1/x < 2.75190 < 4 ln 2, sum eta_C < 0.99254 < 1,
  K >= 12276 unconditionally); sharpens collective cycle margins under
  (H68) to < 4/25 < 1/6 and under (H71) to < 1/7; and lifts L13583's
  occupation exponent beta = 9273/10000 to the union P of all nontrivial
  cycles, more than doubling the flat-cycle decay exponent to
  528529/92730000 > 1/176.
tags: []
sources: []
id: L13628
statement: |
  For the shortcut map T(x) = x/2 (x even), (3x + 1)/2 (x odd) on the
  positive integers, let P be the set of points of all nontrivial
  positive T-cycles (outside {1, 2}), F(V) = #(P cap [1, V]),
  theta = log_2 3, and for each nontrivial cycle C with least period n,
  K odd points, and minimum element z_C = min C, put eta_C = n - K theta.
  Let (H68) and (H71) denote the hypotheses that every positive integer
  below 2^68 (respectively 2^71) reaches 1 under T.
  (1) EFFECTIVE COLLECTIVE CYCLE MARGINS (using L13496):
  (1a) Unconditionally (without (H68) or any external computation
  hypothesis), every integer 1 <= x < 2^24 reaches 1 under T,
  sum_(x in P) 1/x < 2.75190 < 4 ln 2, and
  sum_C eta_C <= (1 / (4 ln 2)) sum_(x in P) 1/x < 0.99254 < 1 (sum over
  all nontrivial positive T-cycles, each once). Consequently, every
  nontrivial positive T-cycle satisfies n = ceil(K theta) and K >= 12276.
  (1b) Under (H68), sum_(x in P) 1/x < 0.41840 and
  sum_C eta_C < 0.15091 < 4/25 < 1/6.
  (1c) Under (H71), sum_(x in P) 1/x < 0.37050 and
  sum_C eta_C < 0.13363 < 1/7.
  (2) UNCONDITIONAL UNION-OF-CYCLES EXPONENT UPGRADE (using L13496,
  L13533, and L13583): put beta = 9273/10000 and eta = 727/10000. There
  exists an absolute (non-effective) constant C_1 >= 1 such that:
  (2a) F(V) <= C_1 V^(9273/10000) for every real V >= 1;
  (2b) sum_(z_C >= Z) eta_C <= (2500 C_1 / (727 ln 2)) Z^(-727/10000)
  for every real Z >= 1;
  (2c) every flat nontrivial positive cycle C (ratio of largest to
  smallest odd-run start at most the number of runs m) with K odd points
  satisfies
  eta_C <= (2500 C_1^(10000/9273) / (727 ln 2)) (2 log_2(2K) / K)^(528529/92730000),
  with 528529/92730000 = 0.0056996549... > 1/176. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13496, L13533, L13583]
created: 2026-12-07T10:45:41Z
updated: 2026-12-07T10:55:05Z
---

# theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_proof|_proof]]: Proof of L13628: self-contained mod-2^16 affine descent sieve on
1 <= x < 2^24, exact K >= 12276 floor, sub-dyadic 3q-grid class-count
and absorbing-barrier DP recursion up to 3 * 2^460 with L13496(a)
tail 25/2^20, and bijective orbit-charging lift of L13583 to the union
P of all nontrivial cycles.

[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/evidence/_index|evidence/]]: Exact integer, Fraction, and 256-bit flint.arb verification suite for
L13628: self-contained mod-2^16 descent sieve on 1 <= x < 2^24,
exact K >= 12276 floor, 3q class-count lemma and L13496(a) constants,
dual independent exact-Fraction 8-multiplier absorbing-barrier
certificates for f in {24, 68, 71}, Part 2 exponents, and controls.

***

**Every nontrivial positive `T`-cycle satisfies `n = ceil(K log_2 3)` and
`K >= 12276` unconditionally (with zero external verification
hypotheses), collective cycle margins sharpen to `< 1/6` under `(H68)`
and `< 1/7` under `(H71)`, and `L13583`'s exponent `beta = 9273/10000`
lifts to the union `P` of all nontrivial cycles, more than doubling the
flat-cycle margin exponent to `528529/92730000 > 1/176`.**

## Statement

Let `P subset Z_(>=1)` be the union of all nontrivial positive cycles of
the shortcut map `T(x) = x/2` (`x` even), `(3x + 1)/2` (`x` odd),
`F(V) = #(P cap [1, V])`, `theta = log_2 3`, and for each nontrivial
cycle `C` of least period `n` with `K` odd points and minimum `z_C = min C`,
put `eta_C = n - K theta > 0`. Let `(H68)` and `(H71)` denote the
hypotheses that every positive integer below `2^68` (respectively `2^71`)
reaches `1` under `T`.

- **Part 1 (Effective collective cycle margins, using `L13496` only):**
  - **(1a) Unconditional (zero external computation hypotheses):** Every
    integer `1 <= x < 2^24` reaches `1` under `T`, and
    `sum_(x in P) 1/x < 2.75190 < 4 ln 2`,
    `sum_C eta_C <= (1 / (4 ln 2)) sum_(x in P) 1/x < 0.99254 < 1`.
    Consequently, unconditionally, every nontrivial positive `T`-cycle
    satisfies `n = ceil(K theta)` and `K >= 12276`.
  - **(1b) Under `(H68)` (Barina 2020):**
    `sum_(x in P) 1/x < 0.41840` and
    `sum_C eta_C < 0.15091 < 4/25 < 1/6` (tightening `L13496`'s `< 1/4`
    by `39.6%`).
  - **(1c) Under `(H71)` (Barina 2025):**
    `sum_(x in P) 1/x < 0.37050` and
    `sum_C eta_C < 0.13363 < 1/7` (tightening `L13496`'s `0.2173...` at
    `2^71` by `38.5%`).
- **Part 2 (Unconditional `L13583` union-of-cycles upgrade, using
  `L13496`, `L13533`, `L13583`):** Put `beta = 9273/10000 = 0.9273` and
  `eta = 1 - beta = 727/10000 = 0.0727`. There exists an absolute
  (non-effective) constant `C_1 >= 1` such that:
  - **(2a)** `F(V) <= C_1 V^(9273/10000)` for all real `V >= 1`
    (breaking the binary entropy threshold `H_2(log_3 2) = 0.949955...`);
  - **(2b)** `sum_(z_C >= Z) eta_C <= (2500 C_1 / (727 ln 2)) Z^(-727/10000)`
    for all real `Z >= 1`;
  - **(2c)** every flat nontrivial positive cycle `C` (ratio of largest
    to smallest odd-run start at most the number of runs `m`) with `K`
    odd points satisfies
    `eta_C <= (2500 C_1^(10000/9273) / (727 ln 2)) (2 log_2(2K) / K)^(528529/92730000)`,
    where `528529/92730000 = 0.0056996549... > 1/176 = 0.00568181...`.

The complete proof is on [the proof page](_proof.md).

## What it says

In
[[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496 (tier 1)]],
the dyadic recursion `V_j = 3 * 2^j` required a floor of at least `2^40`
to force `sum 1/x < 4 ln 2`, leaving `n = ceil(K theta)` dependent on
external verification below `2^68`. Two elementary refinements remove
that dependence completely:

1. **8-multiplier `3q`-grid with absorbing-barrier DP.** Replacing the
   single dyadic grid `3 * 2^j` by the 8 odd multiples of `3`
   `M in {3, 9, 15, 21, 27, 33, 39, 45}` (each residue class mod `2^j`
   contains at most `2q = 2(M/3)` non-multiples of `3` in `[1, M 2^j]`)
   and tracking exact survival counts of binary parity words whose
   prefix sums stay above the barrier `T^t(x) > 2^f` for every
   `1 <= t <= j` drops the required floor from `2^40` down to `2^24`.
2. **Self-contained `1 <= x < 2^24` verification.** A pure-Python
   mod-`2^16` affine descent sieve eliminates `63422` of `65536` residue
   classes (`96.77%`) and checks all `539070` remaining starts below
   `2^24` in under one second, certifying `P cap [1, 2^24] = empty`
   without external tables.
3. **Bijective lift of `L13583` to `P`.** Because `T : P -> P` is a
   bijection, the low-density orbit-charging step of
   [[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583]]
   applies simultaneously to the entire union `P` (not just one cycle),
   replacing `L13496`'s `19/20` by `9273/10000` (`+45.4%` tail decay
   exponent) and raising the flat-cycle exponent from `1/380` to
   `528529/92730000 > 1/176`.

## What it does not give

- **No exclusion of nontrivial cycles in general.** All clauses bound
  margins and counts of any hypothetical nontrivial cycles; nothing here
  asserts or disproves existence.
- **Part 2 constants are non-effective.** `C_1` inherits the
  non-effective Subspace-theorem threshold `h_0` of `L13533` clause (c).
- **Hypotheses `(H68)` and `(H71)` are assumed, not certified.** Only
  clauses `(1b)` and `(1c)` use them; `(1a)` and all of Part 2 hold
  unconditionally.

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review is
filed under the verification contract, and no Lean declaration covers the
claim. Part 1 `(1a)` depends only on tier-1 `L13496` and its own
self-contained `1 <= x < 2^24` certificate.

**Dependency roles.**

- [[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496 (tier 1)]]
  supplies Lemmas 2.1, 2.2, and 4.1 (parity-class bijection, affine
  upper bound, and `eta_C` vs. reciprocal mass) plus Clause (a)
  (`F(V) <= 10 V^(19/20)` for the tail `V >= 3 * 2^460`).
- [[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533 (tier 0)]]
  and
  [[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583 (tier 0)]]
  supply the high-density count `2^(nu h)` at horizon `L = 87/50`,
  `p_0 = 63092/100000`, `nu < 9273/10000`, and low-density drop bound
  used solely in Part 2.
- [[../library/barina_2020_convergence_verification/_index|Barina (2020)]]
  and
  [[../library/barina_2025_improved_verification_limit/_index|Barina (2025)]]
  (both read status *claims checked*) supply the attributions for `(H68)`
  in `(1b)` and `(H71)` in `(1c)`.

## How to verify

Read [the proof page](_proof.md), then run the executable suite from the
repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/evidence/main.py
```

The default full run takes about 19 seconds under `python -O` and
executes the full mod-`2^16` sieve on `1 <= x < 2^24`, the exact 256-bit
`K >= 12276` floor, both independent exact-`Fraction` constructions
(bisection vs. linear search) of the 8-multiplier absorbing-barrier
certificate for all three floors `f in {24, 68, 71}`, Part 2 exponent
identities, and negative controls. Pass `--quick` (about 6 seconds) to
run the full `2^24` sieve, `K >= 12276`, both constructions of the
unconditional `f = 24` certificate, Part 2 checks, and controls.

## Roadmap

- [ ] Independent fresh-context adversarial verification of Part 1
      (tier 1; all Part 1 dependencies are already tier 1).
- [ ] Effective (explicit-constant) union count `F(V) <= C_1 V^beta`
      with `beta < H_2(log_3 2)`.
