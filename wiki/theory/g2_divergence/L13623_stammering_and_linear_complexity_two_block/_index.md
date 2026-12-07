---
name: theory/g2_divergence/L13623_stammering_and_linear_complexity_two_block
desc: |
  Zero-import stammering and linear factor-complexity irrationality and
  explicit height floors for prefix-free expanding two-block Collatz
  pairs (thresholds < 28.12183 for L1206, < 17.65484 for L9960, < 7.56910
  for L9400: excluding Sturmian, Arnoux-Rauzy, IET, Thue-Morse,
  Rudin-Shapiro, Paperfolding, Period-Doubling, and Baum-Sweet words),
  plus a universal upper-density complexity floor for arbitrary divergent
  orbits diverging to +infinity at critical density 1/log_2 3.
tags: []
sources: []
id: L13623
statement: |
  Let T(x) = (3x + 1)/2 (odd), x/2 (even) be the shortcut Collatz map on
  Z and Z_2. Let B_0, B_1 in {0, 1}^+ be a prefix-free expanding
  two-block pair with lengths L_a >= 1, odd counts O_a >= 1, affine maps
  B_a(x) = (3^(O_a) x + C_a)/2^(L_a), D_a = 3^(O_a) - 2^(L_a) > 0,
  distinct fixed points x^*_a = -C_a/D_a in Q, log-growth rates
  g(a) = O_a log_2 3 - L_a > 0, L_min = min(L_0, L_1),
  g_max = max(g(0), g(1)), and gamma = max(|x^*_0|, |x^*_1|). For finite
  block words W, write L(W), O(W), G(W) = O(W) log_2 3 - L(W); for
  c in {0, 1}^N, let x(c) in Z_2 be the unique 2-adic integer with parity
  word B_(c_0) B_(c_1) ... and p_c(n) its block factor complexity.
  (a) STAMMERING IRRATIONALITY AND EFFECTIVE HEIGHT FLOOR: if c is not
  eventually periodic and has infinitely many prefixes U_n V_n V'_n
  (V'_n a prefix of V_n^infinity) with
  limsup_(n -> infinity) (L(V'_n) - G(U_n) - G(V_n)) = +infinity, then
  x(c) not in Q (excluding all odd-denominator rationals and integers of
  either sign). If moreover x^*_0, x^*_1 < 0, then for every c (periodic
  or not) with prefix U V V', every positive integer x_0 >= 1 following
  U V V' satisfies log_2(x_0 + gamma) >= L(V') - G(U) - G(V).
  (b) LINEAR FACTOR-COMPLEXITY THRESHOLD AND EXPLICIT FAMILIES: every
  non-eventually-periodic c with liminf_(n -> infinity) p_c(n)/n < L_min / g_max
  (< 28.12183... for L1206, < 17.65484... for L9960, < 7.56910... for
  L9400) has x(c) not in Q. If x^*_0, x^*_1 < 0 and p_c(n) <= kappa n + C_0
  for all n >= 1 with kappa < L_min / g_max, every positive integer x_0
  following the first N >= C_0 + kappa + 1 blocks obeys
  log_2(x_0 + gamma) >= ((L_min - g_max kappa)/(kappa + 1)) N -
  (((L_min + g_max)/(kappa + 1)) C_0 + L_min - g_max kappa).
  In particular, x(c) not in Q holds on L1206, L9960, and L9400 for every
  Sturmian word, every non-eventually-periodic binary coding of a ternary
  Arnoux-Rauzy or episturmian word, Thue-Morse, Rudin-Shapiro, Regular
  Paperfolding, Period-Doubling, Baum-Sweet, and every non-eventually-periodic
  binary coding of a k-interval exchange word (k <= 8 for L9400, k <= 18
  for L9960, k <= 29 for L1206).
  (c) UNIVERSAL UPPER-DENSITY COMPLEXITY FLOOR FOR DIVERGENT ORBITS: for
  every divergent positive T-orbit n >= 1 with binary parity word w,
  upper odd density theta_bar = limsup_(k -> infinity) O(k)/k in
  [1/log_2 3, 1], and binary factor complexity p_w(m),
  liminf_(m -> infinity) p_w(m)/m >= 1/(theta_bar log_2 3 - 1) when
  theta_bar > 1/log_2 3, and equals +infinity when theta_bar = 1/log_2 3.
  In particular, liminf p_w(m)/m >= 1/(log_2 3 - 1) = 1.70951... always,
  >= 17.65484... for depth <= 2, and >= 5.29880... for depth <= 3.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T10:43:42Z
---

# theory/g2_divergence/L13623_stammering_and_linear_complexity_two_block

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13623_stammering_and_linear_complexity_two_block/_proof|_proof]]: Proof of L13623: backward convexity of inverse affine block maps on
[x_min, x_max], exact integer divisibility vs Archimedean height bound
for stammering prefixes, pigeonhole repetition yielding linear-complexity
thresholds and effective height floors, named word verifications, and
distinct-values harmonic bound for arbitrary divergent orbits.

[[theory/g2_divergence/L13623_stammering_and_linear_complexity_two_block/evidence/_index|evidence/]]: Exact Fraction/integer and 256-bit flint.arb verification for L13623:
backward convexity and exact divisibility on L1206, L9960, L9400,
complexity and upper-density thresholds, Fibonacci/Thue-Morse/Paperfolding/
Period-Doubling/Rudin-Shapiro/Baum-Sweet properties, and orbit harmonic
product bounds.

***

**Zero-import stammering and linear factor-complexity irrationality and
effective height floors across prefix-free expanding two-block Collatz
pairs (`L1206`, `L9960`, `L9400`), excluding all classical low-complexity
and automatic words, together with a universal upper-density complexity
floor for arbitrary divergent `T`-orbits that diverges to `+infinity` at
critical density `1/log_2 3`.**

## Statement

Let `B_0, B_1 in {0, 1}^+` be a prefix-free expanding two-block pair for
shortcut `T` with lengths `L_a`, odd counts `O_a`, distinct fixed points
`x^*_a = -C_a / (3^(O_a) - 2^(L_a))`, log-growth rates
`g(a) = O_a log_2 3 - L_a > 0`, `L_min = min(L_0, L_1)`,
`g_max = max(g(0), g(1))`, and `gamma = max(|x^*_0|, |x^*_1|)`.

- **(a) Stammering irrationality and effective height floor.** If `c` is
  not eventually periodic and admits prefixes `U_n V_n V'_n` (`V'_n` a
  prefix of `V_n^infinity`) with `limsup (L(V'_n) - G(U_n) - G(V_n)) = +infinity`,
  then `x(c) not in Q`. When `x^*_0, x^*_1 < 0`, every positive integer
  `x_0 >= 1` following a prefix `U V V'` of any `c` obeys
  `log_2(x_0 + gamma) >= L(V') - G(U) - G(V)`.
- **(b) Linear factor-complexity threshold and explicit excluded
  families.** Every non-eventually-periodic `c` with
  `liminf p_c(n)/n < L_min / g_max` (`< 28.12183...` on `L1206`,
  `< 17.65484...` on `L9960`, `< 7.56910...` on `L9400`) satisfies
  `x(c) not in Q`, with an explicit linear-in-`N` height floor whenever
  `p_c(n) <= kappa n + C_0` (`kappa < L_min / g_max`) and
  `x^*_0, x^*_1 < 0`. This excludes Sturmian, ternary Arnoux-Rauzy /
  episturmian, Thue-Morse, Rudin-Shapiro, Regular Paperfolding,
  Period-Doubling, Baum-Sweet, and `k`-IET words (`k <= 8` on `L9400`,
  `k <= 18` on `L9960`, `k <= 29` on `L1206`) on all three targets.
- **(c) Universal upper-density complexity floor for divergent orbits.**
  Every divergent positive `T`-orbit `n >= 1` with binary parity word `w`
  and upper odd density `theta_bar = limsup O(k)/k in [1/log_2 3, 1]`
  satisfies `liminf p_w(m)/m >= 1/(theta_bar log_2 3 - 1)` when
  `theta_bar > 1/log_2 3`, and `liminf p_w(m)/m = +infinity` when
  `theta_bar = 1/log_2 3` (giving `>= 1.70951...` unconditionally,
  `>= 17.65484...` for depth `<= 2`, and `>= 5.29880...` for depth `<= 3`).

The complete proof is on [the proof page](_proof.md).

## What it says

Because each inverse affine map `B_a^(-1)(y) = r_a y + (1 - r_a) x^*_a`
is a strict convex contraction on `[x_min, x_max]`, every eventually
periodic 2-adic limit `x(U V^infinity)` sits inside `[x_min, x_max]`.
Comparing a putative rational or integer follower `x_0` against
`x(U V^infinity)` on a stammering prefix `U V V'` pits exact `2`-adic
divisibility `2^(L(U) + L(V) + L(V'))` against the Archimedean size
`(|A| + B gamma) 3^(O(U) + O(V))`, yielding both irrationality and
effective linear height floors with zero corpus imports. Pigeonhole
over `p_c(n) + 1` length-`n` factors turns sublinear or linear factor
complexity immediately into stammering prefixes, closing the full
zoo of classical low-complexity and automatic words across `L1206`,
`L9960`, and `L9400`. On arbitrary divergent orbits, the same pigeonhole
step combined with the distinct-values harmonic bound establishes an
unconditional complexity floor that blows up to `+infinity` at the
critical upper density `1/log_2 3`.

## What it does not give

- **No exclusion of high-complexity positive-entropy two-block words.**
  Generic positive-entropy choice sequences have exponential factor
  complexity `p_c(n) ~ 2^(h n)` and are not reached by clause (b). For
  multi-gap exponential schedules and Cantor/Mahler fractal languages
  with high complexity, see
  [[theory/g2_divergence/L13624_multigap_subspace_two_block_exclusions/_index|L13624]]
  and
  [[theory/g2_divergence/L13625_padic_order_one_mahler_two_block/_index|L13625]].
- **No settlement of `L1206`, `L9960`, `L9400`, or `L528` in full.**

## What was on file and what is new

[[theory/g2_divergence/L544_deep_funnel_single_inequality/_index|L544]]
recorded Dubickas's universal `1/(log_2 3 - 1)` complexity floor as an
unproved external citation, and
[[theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/_index|L13593]]
and
[[theory/g2_divergence/L13594_two_block_single_run_and_double_run_exclusions/_index|L13594]]
covered quadratic, single-run, and double-run schedules. This card
proves the complete zero-import stammering and linear-complexity
exclusion machinery across `L1206`, `L9960`, and `L9400` and proves and
refines the universal orbit complexity floor as a function of
`theta_bar`, showing no linear-complexity divergent orbit exists at
critical upper density `1/log_2 3`.

## Standing

Proved, tier 0: author-recorded by Plasma AI. Zero corpus dependencies;
every step is completely self-contained. No independent review is filed
under the verification contract, and no Lean declaration covers the
claim.

**Area frame.**
[[theory/g2_divergence/_index|The g2_divergence chapter frames aperiodic exclusions on two-block languages and factor complexity of divergent orbits]].

**Comparison-only references.**
[[theory/models_computation/guarded_mod8/L1206_two_block_positive_integrality/_index|L1206]],
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960]],
[[theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|L9400]],
and
[[theory/g2_divergence/L544_deep_funnel_single_inequality/_index|L544]]
are referenced for comparison and target instantiation only; no proof
step consumes them.

## How to verify

Read [the proof page](_proof.md), then run the verification driver from
the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13623_stammering_and_linear_complexity_two_block/evidence/main.py
```

Both default and `--quick` runs complete in under two seconds and check
backward convexity, exact divisibility and height bounds on `L1206`,
`L9960`, and `L9400`, 256-bit `flint.arb` thresholds, named word
identities, and the distinct-values harmonic bound.

## Roadmap

- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] Extend complexity bounds toward superlinear or positive-entropy
      divergent parity words
