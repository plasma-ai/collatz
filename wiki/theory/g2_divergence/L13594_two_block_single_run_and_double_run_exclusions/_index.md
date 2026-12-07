---
name: theory/g2_divergence/L13594_two_block_single_run_and_double_run_exclusions
desc: |
  Zero-import single-run, exponential-gap, positive-entropy, and
  double-run (generalized Theorem DR-0) exclusions for expanding
  two-block Collatz pairs with distinct fixed points, simultaneously
  covering L1206, L9960, and L9400 (lower topological entropy above
  0.965, 0.946, and 0.883 for single-run exclusions, and zero-excess
  double-run boundary via ord_(2^E)(3) = 2^(E-2)).
tags: []
sources: []
id: L13594
statement: |
  T is the shortcut map on Z and Z_2: T(x) = x/2 for even x and
  T(x) = (3x + 1)/2 for odd x. Let B_0, B_1 in {0, 1}^+ be nonempty
  shortcut-T parity words of lengths L_a >= 1 and odd counts O_a >= 1
  (a in {0, 1}), with affine block maps
  B_a(x) = (3^(O_a) x + C_a) / 2^(L_a), D_a = 3^(O_a) - 2^(L_a) > 0,
  distinct fixed points x^*_a = -C_a / D_a in Q (x^*_0 != x^*_1), and
  log-growth rates g(a) = O_a log_2 3 - L_a > 0. For c = (a_0, a_1, ...)
  in {0, 1}^N, let x(c) in Z_2 be the unique 2-adic integer with parity
  word B_(a_0) B_(a_1) ..., and set G_m = sum_(i=0)^(m-1) g(a_i).
  (a) SINGLE-RUN, EXPONENTIAL-GAP, AND POSITIVE-ENTROPY IRRATIONALITY:
  if c has infinitely many ones at 0 <= I_0 < I_1 < ... with
  g_K = I_(K+1) - I_K - 1 >= 0, then:
  (a1) if limsup_(K->infinity) (L_0 g_K - G_(I_K)) = +infinity, then
  x(c) is not in Q (so no rational or integer of either sign follows any
  tail of c);
  (a2) if K = o(I_K) and limsup_(K->infinity) I_(K+1)/I_K > (O_0 log_2 3)/L_0,
  then x(c) is not in Q (thresholds 1.0255639... and 1.0302256... for
  L1206 B_0 and B_1, 1.0566416... for L9960, 1.1321160... for L9400);
  (a3) putting g_max = max(g(0), g(1)), for every eps > 0 there is an
  explicit sublanguage F_eps subset {0, 1}^N with lower topological
  entropy liminf_(N->infinity) (1/N) log_2 #{length-N prefixes of F_eps}
  >= L_0 / (L_0 + g_max + eps) such that x(c) is not in Q for every
  c in F_eps (approaching 0.96566... and 0.97066... for L1206,
  0.94639... for L9960, and 0.88330... for L9400).
  (b) GENERALIZED THEOREM DR-0 AT THE ZERO-EXCESS BOUNDARY: suppose
  additionally that {B_0, B_1} is prefix-free (B_0 and B_1 differ before
  min(L_0, L_1), covering L1206, L9960, and L9400). If c contains
  infinitely many disjoint stretches in order, the i-th starting at
  block index j_i (j_0 < j_1 < ...) and consisting of
  B_0^(k_i + 1) B_1^(k'_i + 1) B_0 (k_i >= 1, k'_i >= 0), such that:
  (1) G_(j_i) - L_0 k_i <= B for some real B and all i >= 0, and
  (2) for every fixed integer r >= 1,
  lim_(i->infinity) (L_1 min_(0 <= s <= r) k'_(i+s) - log_2(O_0
  max_(0 <= s <= r) k_(i+s))) = +infinity,
  then no integer x_0 in Z (of either sign) has a shortcut-T parity word
  ending with any tail of B_(a_0) B_(a_1) ... .
  Completely self-contained with zero corpus dependencies. None of the
  open full two-block exclusions L1206, L9960, or L9400 is settled in
  full here. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-07T09:15:13Z
updated: 2026-12-07T09:33:28Z
---

# theory/g2_divergence/L13594_two_block_single_run_and_double_run_exclusions

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13594_two_block_single_run_and_double_run_exclusions/_proof|_proof]]: Self-contained proof of L13594: inline derivation of the unified
fixed-point 2-adic series, 2-adic Liouville truncation bound for the
single-run and exponential-gap criteria, explicit positive-entropy
sublanguage F_eps, and generalized Theorem DR-0 via growth envelope,
pigeonhole on M_i, prefix-free periodicity exclusion, and
ord_(2^E)(3) = 2^(E-2).

[[theory/g2_divergence/L13594_two_block_single_run_and_double_run_exclusions/evidence/_index|evidence/]]: Exact integer/Fraction and 256-bit flint.arb verification for L13594:
exponential-gap thresholds and positive-entropy lower bounds for
L1206, L9960, and L9400, prefix-freeness, ord_(2^E)(3) = 2^(E-2) for
3 <= E <= 25, growth-envelope induction, and exact double-run
congruences on finite positive integer segments.

***

**For every expanding two-block Collatz pair with distinct fixed points,
unbounded single-run excess forces 2-adic irrationality across explicit
positive-entropy sublanguages (approaching entropy `0.97066...`,
`0.94639...`, `0.88330...` on `L1206`, `L9960`, `L9400`), and
generalized double-run stretches exclude all integers of either sign
right at the zero-excess boundary.**

## Statement

Let `B_0, B_1` be nonempty shortcut-`T` parity words of lengths
`L_a >= 1` and odd counts `O_a >= 1` with expanding affine block maps
`B_a(x) = (3^(O_a) x + C_a)/2^(L_a)`, `D_a = 3^(O_a) - 2^(L_a) > 0`,
distinct fixed points `x^*_0 != x^*_1`, log-growth rates
`g(a) = O_a log_2 3 - L_a > 0`, and cumulative growth
`G_m = sum_(i=0)^(m-1) g(a_i)`.

- **(a) Single-run, exponential-gap, and positive-entropy
  irrationality.** Let `c in {0, 1}^N` have infinitely many ones at
  `0 <= I_0 < I_1 < ...` with `g_K = I_(K+1) - I_K - 1`.
  - *(a1)* If `limsup_(K->infinity) (L_0 g_K - G_(I_K)) = +infinity`,
    then `x(c) not in Q` (excluding every rational and integer of either
    sign on any tail of `c`).
  - *(a2)* If `K = o(I_K)` and
    `limsup I_(K+1)/I_K > (O_0 log_2 3)/L_0`, then `x(c) not in Q`
    (thresholds `1.0255639...` and `1.0302256...` for `L1206` `B_0` and
    `B_1`, `1.0566416...` for `L9960`, and `1.1321160...` for `L9400`).
  - *(a3)* With `g_max = max(g(0), g(1))`, for every `eps > 0` there is
    an explicit sublanguage `F_eps subset {0, 1}^N` of lower topological
    entropy at least `L_0 / (L_0 + g_max + eps)` (approaching
    `0.96566...` / `0.97066...` for `L1206`, `0.94639...` for `L9960`,
    and `0.88330...` for `L9400`) on which `x(c) not in Q` for every
    `c in F_eps`.
- **(b) Generalized Theorem DR-0 at the zero-excess boundary.** Suppose
  `{B_0, B_1}` is prefix-free. If `c` contains infinitely many disjoint
  stretches `B_0^(k_i + 1) B_1^(k'_i + 1) B_0` (`k_i >= 1`,
  `k'_i >= 0`) starting at block indices `j_0 < j_1 < ...` such that:
  (1) `G_(j_i) - L_0 k_i <= B` for a constant `B` and all `i >= 0`; and
  (2) for every fixed integer `r >= 1`,
  `lim_(i->infinity) (L_1 min_(0 <= s <= r) k'_(i+s) - log_2(O_0 max_(0 <= s <= r) k_(i+s))) = +infinity`,
  then no integer `x_0 in Z` (of either sign) has a shortcut-`T` parity
  word ending with any tail of `B_(a_0) B_(a_1) ...`.

The complete self-contained proof is on [the proof page](_proof.md).

## What it says

Clause (a) extracts the exact 2-adic Liouville threshold of the unified
fixed-point series: a single run of `g_K` blocks `B_0` creates 2-adic
approximation excess `L_0 g_K + L_1 - G_(I_K)`, excluding all rationals
of either sign whenever that excess is unbounded and yielding explicit
positive-entropy irrational sublanguages `F_eps` of entropy arbitrarily
close to `L_0/(L_0 + g_max)`. Clause (b) closes the exact zero-excess
boundary `G_(j_i) - L_0 k_i <= B` where clause (a) loses its margin:
the bounded integer quotients `M_i` must repeat by pigeonhole, and a
second run `B_1^(k'_i + 1)` forces `3^(O_0(k_v - k_u)) == 1 (mod 2^E)`,
which `ord_(2^E)(3) = 2^(E - 2)` contradicts unless the parity tail is
purely `B_1^infinity` (ruled out by prefix-freeness and the trailing
`B_0`).

## What it does not give

- **No settlement of `L1206`, `L9960`, or `L9400` in full.** Neither
  clause excludes arbitrary bounded-run aperiodic sequences (such as
  balanced sequences with bounded `g_K`).
- **Clause (b) excludes integers only, not arbitrary odd-denominator
  rationals.** Unlike clause (a) and
  [[theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/_index|L13593]],
  the pigeonhole argument in clause (b) relies on integrality of the
  states `x_m` to make `M_i` integer-valued.

## What was on file and what is new

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/pf_h2_minus_two_block_words/_index|The two-block PF-H2-minus lead]]
recorded an unfiled version of Theorem DR-0 specialized to `L1206`
(and writing `k_(i+r)` in place of `max_(0 <= s <= r) k_(i+s)`). This
claim files the complete zero-import proof of generalized Theorem DR-0
for arbitrary prefix-free expanding two-block pairs (covering `L1206`,
`L9960`, and `L9400`, with `max_(0 <= s <= r) k_(i+s)` handling
non-monotone `k_i`), together with the unified single-run,
exponential-gap, and positive-entropy irrationality criterion.

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review is
filed under the verification contract, and no Lean declaration covers
the claim.

**Area frame.**
[[theory/g2_divergence/_index|The g2_divergence chapter frames aperiodic exclusions on two-block Collatz languages]].

**Dependency roles.** No corpus claim or external theorem is consumed.

**Comparison-only references.** `L1206`, `L9960`, `L9400`, and `L13593`
are named as targets or companion exclusions only; no proof step
consumes them.

## How to verify

Read [the proof page](_proof.md), then run the exact verification
driver from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13594_two_block_single_run_and_double_run_exclusions/evidence/main.py
```

Both default and `--quick` runs complete in under one second and check
the 256-bit `flint.arb` exponential-gap thresholds and positive-entropy
lower bounds, prefix-freeness, `ord_(2^E)(3) = 2^(E - 2)` for
`3 <= E <= 25`, the exact growth-envelope induction, and the exact
double-run congruences on genuine finite integer segments of `L1206`,
`L9960`, and `L9400`.

## Roadmap

- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] Exclude bounded-run aperiodic schedules on `L1206`, `L9960`, and
      `L9400`
