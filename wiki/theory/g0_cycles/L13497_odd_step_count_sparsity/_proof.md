---
name: theory/g0_cycles/L13497_odd_step_count_sparsity/_proof
desc: |
  Proof of the sparsity of odd-step counts: consecutive counts in an
  interval, the measure of L328 for each gap, the collective margin of
  L13496 for their sum, and convexity.
tags: []
sources: []
created: 2026-11-29T09:08:06Z
updated: 2026-11-29T11:17:03Z
---

# theory/g0_cycles/L13497_odd_step_count_sparsity/_proof

***

This is the author-recorded proof of [the claim](_index.md). It is a
composition: each input is used as its own page states it.

## 1. Setting and inputs

`T(x) = x/2` for even x and `T(x) = (3x+1)/2` for odd x, on the positive
integers; `theta = log2 3`. For a nontrivial cycle C with n points, K of
them odd, `eta_C = n - K theta`. (H68) is the hypothesis that the
T-orbit of every positive integer below `2^68` contains 1.

The inputs:

- **L13496, claim (b), second sentence.** Under (H68), the sum of
  `eta_C` over all nontrivial cycles C, each cycle once, is less than
  `1/4`. Its Lemma 4.1 (ii) gives `eta_C > 0` for every nontrivial
  cycle.
- **L328.** For all integers p and all integers `q >= 1`,
  `|log2 3 - p/q| > 1 / (360 q^(143/10))`.

## 2. The proof

Assume (H68). Fix a real a and a real `H > 0`, and let
`K_1 < K_2 < ... < K_s` be the odd-step counts in `[a, a + H]`. If
`s <= 1` there is nothing to prove, since the bound exceeds 1. Let
`s >= 2`. For each i choose a nontrivial cycle `C_i` with `K_i` odd
points, and let `n_i` be its number of points and `eta_i = eta_(C_i)`.
The `C_i` are distinct, since their K differ. For `1 <= i < s` put

    d_i = K_(i+1) - K_i,    p_i = n_(i+1) - n_i.

Each `d_i` is an integer `>= 1`, each `p_i` an integer, and
`d_1 + ... + d_(s-1) = K_s - K_1 <= H`.

**Each gap.** `eta_(i+1) - eta_i = p_i - d_i theta`. L328 with `p = p_i`
and `q = d_i`, multiplied by `d_i`, gives

    |d_i theta - p_i| > 1 / (360 d_i^(133/10)),

since `143/10 - 1 = 133/10`.

**All gaps.** The `eta_i` are positive, so
`|eta_(i+1) - eta_i| < eta_i + eta_(i+1)`, and each `eta_i` occurs in at
most two of these sums. By L13496,

    sum_{i=1}^{s-1} 1 / (360 d_i^(133/10))
        < sum_{i=1}^{s-1} (eta_i + eta_(i+1))
        <= 2 sum_{i=1}^{s} eta_i  <  2 * (1/4)  =  1/2,

the last step because the `C_i` are distinct nontrivial cycles. Hence

    sum_{i=1}^{s-1} d_i^(-133/10) < 180.

**Convexity.** The function `f(u) = u^(-133/10)` is convex and
decreasing on `u > 0`. By Jensen's inequality, with
`dbar = (d_1 + ... + d_(s-1)) / (s - 1) <= H / (s - 1)`,

    sum_{i=1}^{s-1} f(d_i) >= (s - 1) f(dbar) >= (s - 1) f(H / (s - 1))
        = (s - 1)^(143/10) / H^(133/10).

**Conclusion.** `(s - 1)^(143/10) < 180 H^(133/10)`, so

    s - 1 < 180^(10/143) H^(133/143),

using `1 / (143/10) = 10/143` and `(133/10) / (143/10) = 133/143`. ∎

## 3. Consequences

**Density.** The odd-step counts at most X lie in `[0, X]`, an interval
of length X, so there are at most `1 + 180^(10/143) X^(133/143)` of
them, and the odd-step counts have natural density zero.

**Comparison with the per-cycle restriction.** L13496 alone confines an
odd-step count K to `ceil(K theta) - K theta < 1/4`. Put
`c = 180^(10/143)` and

    g(H) = H/4 - 1 - c H^(133/143).

`g(H)` tends to `-1` as H tends to 0 and its second derivative
`c (133/143) (10/143) H^(133/143 - 2)` is positive, so g is strictly
convex on `H > 0` and has at most one positive root, after which it is
positive. The evidence certifies `g(7 * 10^10) < 0 < g(75 * 10^9)` and
brackets the root, `7.3 * 10^10 < H_* < 7.4 * 10^10`. So the bound of
the claim is below `H/4` exactly when `H > H_*`.

## 4. The inputs checked against their statements

- **L328**, as its statement field gives it: "for ALL integers p and ALL
  integers q >= 1, |log2(3) - p/q| > 1 / (360 * q^(143/10))", two-sided,
  strict, with no exceptional q. Here `p = n_(i+1) - n_i` is an integer
  and `q = d_i` is an integer at least 1, because the `K_i` are distinct
  integers in increasing order. The sign of `d_i theta - p_i` is not
  used. L328 stands at tier 1; it derives the measure from Rhin's 1987
  Proposition, which its library card holds at read status claims
  checked, proof not verified.
- **L13496**, claim (b), second sentence: its hypothesis is (H68), which
  this claim assumes; its conclusion is used for the finite family
  `C_1, ..., C_s` of distinct nontrivial cycles, whose margins sum to at
  most the sum over all nontrivial cycles. L13496 stands at tier 1, with
  (H68) assumed and not certified. Its (H68) comes from Barina's report
  of convergence below `2^68`, at read status claims checked,
  computation not audited.

## 5. What the evidence checks

The [evidence program](evidence/main.py) checks, in ball arithmetic, the
exponents and the constant 180; the inequality of section 2 for each gap
`d <= 10^5` and both integers next to `d theta`; Jensen's inequality on
every gap vector with sum at most 16; that the largest count of evenly
split gaps with `sum d_i^(-133/10) < 180` stays below the bound for 2005
values of H; the constant `c`; the bracket of `H_*`; and a control. It
does not rerun L13496, L328 or the published computation. Its finite
checks accompany this proof and do not replace it.
