---
name: theory/g2_divergence/L13624_multigap_subspace_two_block_exclusions
desc: |
  Multi-gap S = {infinity, 2, 3} Subspace Theorem irrationality for
  expanding two-block Collatz pairs via L13593 clause (a) and the
  published finite-place rational Subspace Theorem. Excludes every
  schedule with liminf I_(k+1)/I_k > 1 (arbitrarily close to 1) across
  L1206, L9960, and L9400 in both minority directions, breaking past
  elementary single-gap exponential thresholds.
tags: []
sources: []
id: L13624
statement: |
  Let T(x) = (3x + 1)/2 (odd), x/2 (even) be the shortcut Collatz map on
  Z and Z_2. Let B_0, B_1 in {0, 1}^+ be an expanding two-block pair
  with lengths L_a >= 1, odd counts O_a >= 1, affine maps
  B_a(x) = (3^(O_a) x + C_a)/2^(L_a), D_a = 3^(O_a) - 2^(L_a) > 0, and
  distinct fixed points x^*_a = -C_a/D_a in Q (x^*_0 != x^*_1). Let
  c = (a_0, a_1, ...) in {0, 1}^N have infinitely many ones at
  0 <= I_0 < I_1 < ..., and let x(c) in Z_2 be the unique 2-adic integer
  with parity word B_(a_0) B_(a_1) ... . Put
  P_k = O_0(I_k - k) + O_1 k and Q_k = L_0(I_k - k) + L_1 k.
  (a) MULTI-GAP S-ADIC SUBSPACE IRRATIONALITY: suppose there exist a
  fixed integer m >= 1, a real delta > 0, and an infinite set
  K_set subset Z_(>=m) such that:
  (i) Q_(K + 1) - P_(K - m) log_2 3 >= delta P_K for every K in K_set; and
  (ii) min_(1 <= j <= m) (I_(K - m + j + 1) - I_(K - m + j)) -> +infinity
  as K -> infinity along K_set.
  Then x(c) not in Q (so no rational with odd denominator, and in
  particular no integer of either sign, follows any tail of c).
  (b) ARBITRARY EXPONENTIAL GROWTH alpha > 1: if
  liminf_(k -> infinity) I_(k + 1)/I_k > 1 (for instance
  I_k = floor((1 + eta)^k) for any eta > 0, arbitrarily small), then
  x(c) not in Q on L1206, L9960, and L9400 (and symmetrically upon
  swapping B_0 and B_1).
  Uses L13593 clause (a) for the unified fixed-point 2-adic series
  identity and the published finite-place rational Subspace Theorem for
  S = {infinity, 2, 3} in dimension m + 2 (as recorded in the library).
  None of the open full two-block exclusions L1206, L9960, or L9400 is
  settled in full here.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13593]
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T10:43:42Z
---

# theory/g2_divergence/L13624_multigap_subspace_two_block_exclusions

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13624_multigap_subspace_two_block_exclusions/_proof|_proof]]: Proof of L13624: reduction via L13593 clause (a) to S_inf = sum t_k,
construction of primitive (m + 2)-dimensional integer vectors x_K with
determinant +-1 rational linear forms at S = {infinity, 2, 3}, exact
S-product cancellation, Subspace Theorem hyperplane confinement, 2-adic
ultrametric elimination via growing gaps, and deduction for arbitrary
liminf I_(k + 1)/I_k > 1.

[[theory/g2_divergence/L13624_multigap_subspace_two_block_exclusions/evidence/_index|evidence/]]: Exact int/Fraction and 256-bit flint.arb verification for L13624:
alpha = 1.02 margin beating elementary single-gap thresholds on L1206,
L9960, and L9400, exact integer vector x_K primitivity, 3-adic
divisibility, and exact S-product identities.

***

**Applies the finite-place rational Subspace Theorem at `S = {infinity, 2, 3}`
in dimension `m + 2` to the unified `2`-adic series of `L13593`, proving
irrationality `x(c) not in Q` for every expanding two-block schedule
whose minority-block indices satisfy `liminf I_(k + 1)/I_k > 1` (for any
growth ratio `> 1`, arbitrarily close to `1`) across `L1206`, `L9960`,
and `L9400`.**

## Statement

Let `B_0, B_1 in {0, 1}^+` be an expanding two-block pair for shortcut
`T` with distinct fixed points `x^*_0 != x^*_1`, and let `c in {0, 1}^N`
have infinitely many ones at `0 <= I_0 < I_1 < ...`. Put
`P_k = O_0(I_k - k) + O_1 k` and `Q_k = L_0(I_k - k) + L_1 k`.

- **(a) Multi-gap `S`-adic Subspace irrationality.** Suppose there exist
  a fixed integer `m >= 1`, real `delta > 0`, and an infinite set
  `K_set subset Z_(>=m)` such that
  1. `Q_(K + 1) - P_(K - m) log_2 3 >= delta P_K` for every `K in K_set`, and
  2. `min_(1 <= j <= m) (I_(K - m + j + 1) - I_(K - m + j)) -> +infinity`
     as `K -> infinity` along `K_set`.
  Then `x(c) not in Q` (excluding every odd-denominator rational and
  every integer of either sign).
- **(b) Arbitrary exponential growth `liminf I_(k + 1)/I_k > 1`.** If
  `liminf_(k -> infinity) I_(k + 1)/I_k > 1` (for instance
  `I_k = floor((1 + eta)^k)` for any `eta > 0`), then `x(c) not in Q` on
  `L1206`, `L9960`, and `L9400`, and symmetrically upon swapping `B_0`
  and `B_1`.

The complete proof is on [the proof page](_proof.md).

## What it says

Elementary single-gap irrationality criteria (such as
[[theory/g2_divergence/L13594_two_block_single_run_and_double_run_exclusions/_index|L13594]])
require a single jump `I_(K + 1) / I_K` to exceed the strict block ratio
`(O_0 log_2 3) / L_0` (`1.02556...` on `L1206`, `1.05664...` on `L9960`,
`1.13211...` on `L9400`). Separating the `m` intermediate terms
`t_(K - m + 1), ..., t_K` into distinct coordinates of a primitive
vector `x_K in Z^(m + 2)` allows the Archimedean and `3`-adic norms of
every intermediate term to cancel identically against its `2`-adic norm
(`|x_j|_inf |x_j|_2 |x_j|_3 = 1`), shifting the comparison from
`Q_(K + 1)` versus `P_K log_2 3` to `Q_(K + 1)` versus
`P_(K - m) log_2 3`. Taking `m` large enough that
`(1 + eta)^(m + 1) > (O_0 log_2 3) / L_0` eliminates the elementary
threshold completely down to any `liminf I_(k + 1)/I_k > 1`, while
growing gaps `I_(K - m + j + 1) - I_(K - m + j) -> +infinity` defeat
every rational hyperplane by the `2`-adic ultrametric triangle
inequality.

## What it does not give

- **No effective height floor.** Because the proof invokes the
  non-effective finite-place Subspace Theorem, it gives irrationality
  without an explicit rational height lower bound.
- **No exclusion of sub-exponentially spaced or positive-entropy
  schedules.** Polynomial schedules of degree `>= 3` (`I_k = k^3`) have
  `I_(k + 1)/I_k -> 1` and are not covered by clause (b).

## What was on file and what is new

[[theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/_index|L13593]]
and
[[theory/g2_divergence/L13594_two_block_single_run_and_double_run_exclusions/_index|L13594]]
covered quadratic schedules and single-run jumps past
`(O_0 log_2 3) / L_0`. This card breaks all the way down to arbitrary
`liminf I_(k + 1)/I_k > 1` on `L1206`, `L9960`, and `L9400` via an
`(m + 2)`-dimensional `S = {infinity, 2, 3}` Subspace construction.

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review is
filed under the verification contract, and no Lean declaration covers
the claim.

**Area frame.**
[[theory/g2_divergence/_index|The g2_divergence chapter frames aperiodic exclusions on two-block Collatz languages]].

**Dependency roles.**

- [[theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/_index|L13593 (tier 0), clause (a), supplies the unified fixed-point 2-adic series identity `x(c) = x^*_0 - (1 - r_1)(x^*_0 - x^*_1) sum r_0^(I_k - k) r_1^k`]].
- The proof consumes the published finite-place rational Subspace
  Theorem for `S = {infinity, 2, 3}` in dimension `m + 2`, recorded at
  read status *claims checked* in
  [[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/_index|Evertse-Schlickewei (2002)]]
  (Theorem 3.1) and
  [[../library/corvaja_zannier_2002_subspace_applications/_index|Corvaja-Zannier (2002)]].

**Comparison-only references.**
[[theory/g2_divergence/L13594_two_block_single_run_and_double_run_exclusions/_index|L13594]],
[[theory/models_computation/guarded_mod8/L1206_two_block_positive_integrality/_index|L1206]],
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960]],
and
[[theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|L9400]]
are cited for context and target instantiation only.

## How to verify

Read [the proof page](_proof.md), then run the verification driver from
the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13624_multigap_subspace_two_block_exclusions/evidence/main.py
```

Both default and `--quick` runs complete in under one second and verify
the `alpha = 1.02` multi-gap margins on `L1206`, `L9960`, and `L9400`,
plus exact integer vector primitivity, `3`-adic divisibility, and
`S`-product cancellation.

## Roadmap

- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] Seek effective multi-gap irrationality or Subspace extensions to
      polynomial schedules such as `{k^3}`
