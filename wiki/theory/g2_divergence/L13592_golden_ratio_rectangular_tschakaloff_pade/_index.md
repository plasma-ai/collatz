---
name: theory/g2_divergence/L13592_golden_ratio_rectangular_tschakaloff_pade
desc: |
  Sharp golden-ratio rectangular Tschakaloff-Pade irrationality and
  linear-in-precision rational height floor for T_q(u) = sum q^(l(l-1)/2)
  u^l in Z_2 whenever phi * alpha > b log_2 3 (alpha/b > 0.979560696...,
  covering all alpha >= b at (p, s) = (2, 1)). Completely self-contained
  with zero corpus dependencies.
tags: []
sources: []
id: L13592
statement: |
  Put phi = (1 + sqrt(5))/2. Let alpha, b >= 1 and e, f >= 0 be integers
  such that 2^alpha < 3^b and phi * alpha > b log_2 3. Set
  q = 2^alpha / 3^b in (0, 1), u = 2^e / 3^f > 0, U_1 = max(1, u), and
  c_q = prod_(i>=1) (1 - q^i) > 0, and define the 2-adic Tschakaloff
  series T_q(u) = sum_(l>=0) q^(l(l-1)/2) u^l in Z_2.
  (a) EXPLICIT RECTANGULAR PADE PAIR: there exist integers p >= s >= 1
  with Delta(p, s; alpha, b) = ((p^2 + 2 p s) alpha - (p^2 + s^2) b
  log_2 3)/2 > 0 (for every alpha >= b, (p, s) = (2, 1) suffices). For
  every integer k >= 1, put m = p k, n = s k,
  D_k = m(m - 1)/2 + n(n + 1)/2, Lambda_k = 3^(b D_k + f m),
  Q_(m,n)(Y) = sum_(j=0)^n (-1)^j [n choose j]_q q^(j m) Y^j, and
  P_(m,n)(Y) = sum_(l=0)^m (sum_(j=0)^(min(l, n)) (-1)^j [n choose j]_q
  q^(j m + (l-j)(l-j-1)/2)) Y^l. Then Q_hat_k = Lambda_k Q_(m,n)(u) and
  P_hat_k = Lambda_k P_(m,n)(u) are integers, Q_hat_k is odd,
  |Q_hat_k| <= c_q^(-1) (n + 1) U_1^n Lambda_k,
  |P_hat_k| <= c_q^(-1) (m + 1)^2 U_1^m Lambda_k, and the 2-adic
  remainder R_k = Q_(m,n)(u) T_q(u) - P_(m,n)(u) is nonzero with exact
  valuation V_k = v_2(R_k) = alpha (m(m + 1)/2 + m n) + e(m + n + 1).
  (b) EFFECTIVE HEIGHT FLOOR: for every k >= 1 and every rational
  A/B in Q with B >= 1 odd, gcd(A, B) = 1, H = max(|A|, B), and
  v_2(A/B - T_q(u)) > V_k,
  log_2 H >= V_k - log_2 Lambda_k - m log_2 U_1 - 2 log_2(m + 1)
  - log_2(2/c_q) = Delta(p, s; alpha, b) k^2 - O_(p,s,alpha,b,e,f)(k).
  In particular, for every odd-denominator rational A/B with
  v_2(A/B - T_q(u)) >= W >= 1,
  log_2 H(A/B) >= (1 - ((p^2 + s^2)/(p^2 + 2 p s)) (b log_2 3 / alpha)) W
  - O_(p,s,alpha,b,e,f)(sqrt(W)).
  (c) IRRATIONALITY: T_q(u) is not in Q. [map: 2-adic Tschakaloff series]
status: proved
tier: 0
depends_on: []
created: 2026-12-07T09:15:13Z
updated: 2026-12-07T09:33:28Z
---

# theory/g2_divergence/L13592_golden_ratio_rectangular_tschakaloff_pade

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13592_golden_ratio_rectangular_tschakaloff_pade/_proof|_proof]]: Self-contained proof of L13592: golden-ratio optimization of
(x^2 + 2x)/(x^2 + 1), exact q-binomial Pade vanishing and 2-adic
valuation V_k, exact denominator clearing Lambda_k = 3^(b D_k + f m),
oddness of Q_hat_k, archimedean norm bounds via c_q = (q; q)_infty,
linear-in-precision rational height floor, and irrationality.

[[theory/g2_divergence/L13592_golden_ratio_rectangular_tschakaloff_pade/evidence/_index|evidence/]]: 256-bit flint.arb threshold enclosures and exact Fraction/integer
verification of the rectangular Tschakaloff-Pade construction of
L13592: vanishing range, exact 2-adic remainder valuation V_k,
clearing multiplier Lambda_k, oddness of Q_hat_k, and norm bounds
across seven parameter families including q = 2/3 and sub-unit 49/50.

***

**Rectangular `(p k, s k)` Tschakaloff-Pade approximants prove
2-adic irrationality and an explicit linear-in-precision rational height
floor for `T_q(u) = sum_(l>=0) q^(l(l-1)/2) u^l` throughout the sharp
golden-ratio regime `phi * alpha > b log_2 3` (`alpha/b > 0.979560696...`).**

## Statement

Put `phi = (1 + sqrt(5))/2 = 1.6180339...`. Let `alpha, b >= 1` and
`e, f >= 0` be integers satisfying `2^alpha < 3^b` and
`phi * alpha > b log_2 3` (equivalently
`alpha/b > (log_2 3)/phi = 0.979560696...`). Set
`q = 2^alpha / 3^b in (0, 1)`, `u = 2^e / 3^f > 0`, `U_1 = max(1, u)`,
`c_q = prod_(i>=1) (1 - q^i) > 0`, and
`T_q(u) = sum_(l>=0) q^(l(l-1)/2) u^l in Z_2`.

- **(a) Explicit rectangular Pade pair.** There exist integers
  `p >= s >= 1` with
  `Delta(p, s; alpha, b) = ((p^2 + 2 p s) alpha - (p^2 + s^2) b log_2 3)/2 > 0`;
  whenever `alpha >= b`, `(p, s) = (2, 1)` suffices since
  `8/5 = 1.6 > 1.5849625... = log_2 3`. For each `k >= 1`, with
  `m = p k`, `n = s k`, `D_k = m(m - 1)/2 + n(n + 1)/2`, and
  `Lambda_k = 3^(b D_k + f m)`, the cleared Pade evaluations
  `Q_hat_k = Lambda_k Q_(m,n)(u)` and `P_hat_k = Lambda_k P_(m,n)(u)`
  are integers, `Q_hat_k` is odd,
  `|Q_hat_k| <= c_q^(-1) (n + 1) U_1^n Lambda_k`,
  `|P_hat_k| <= c_q^(-1) (m + 1)^2 U_1^m Lambda_k`, and the remainder
  `R_k = Q_(m,n)(u) T_q(u) - P_(m,n)(u)` is nonzero with exact 2-adic
  valuation `V_k = alpha (m(m + 1)/2 + m n) + e(m + n + 1)`.
- **(b) Effective finite-precision height floor.** Every reduced
  odd-denominator rational `A/B` (`B >= 1` odd, `H = max(|A|, B)`) with
  `v_2(A/B - T_q(u)) > V_k` satisfies
  `log_2 H >= V_k - log_2 Lambda_k - m log_2 U_1 - 2 log_2(m + 1) - log_2(2/c_q) = Delta(p, s; alpha, b) k^2 - O(k)`.
  Hence `v_2(A/B - T_q(u)) >= W` forces
  `log_2 H(A/B) >= (1 - ((p^2 + s^2)/(p^2 + 2 p s)) (b log_2 3 / alpha)) W - O(sqrt(W))`.
- **(c) Irrationality.** `T_q(u) not in Q`.

The complete self-contained proof is on [the proof page](_proof.md).

## What it says

Diagonal (`m = n`) Tschakaloff-Pade approximants have remainder
valuation `(3/2) alpha n^2` against denominator exponent `b n^2 log_2 3`,
which requires `alpha/b > (2/3) log_2 3 = 1.0566416...` and therefore
misses `q = 2/3` (`alpha = b = 1`), `q = 4/9`, and every case with
`alpha/b <= 1.0566416...`. Optimizing the aspect ratio `x = m/n = p/s`
maximizes `(x^2 + 2x)/(x^2 + 1)` at the golden ratio `x = phi`, where
the ratio equals `phi` itself. This lowers the threshold from
`1.0566416...` to `(log_2 3)/phi = 0.979560696...`, covering every
`alpha >= b` uniformly with `(p, s) = (2, 1)` (including `q = 2/3`,
`q = 4/9`, `L1206`, `L9960`, `L9400`, and `L774`) as well as sub-unit
parameters such as `alpha/b = 49/50 = 0.98`.

## What it does not give

- **Nothing when `phi * alpha <= b log_2 3`.** At `alpha/b <= 0.979560696...`,
  `(p^2 + 2 p s)/(p^2 + s^2) <= phi` forces `Delta(p, s; alpha, b) <= 0`
  for every `(p, s)`.
- **No exclusion of non-quadratic Collatz schedules by itself.** This
  card covers pure Tschakaloff series `T_q(u)`; applications to
  two-block Collatz languages live in
  [[theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/_index|L13593]].

## What was on file and what is new

[[theory/g2_divergence/L774_weighted_tschakaloff_pade/_index|L774 (tier 0)]]
proved square Tschakaloff-Pade irrationality at `q = (2^9/3^6)^m` and
`u = (2/3)(2^9/3^6)^p`, and
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/pf_h2_minus_two_block_words/_index|the two-block PF-H2-minus lead]]
cited an unproved square Lemma P requiring `(3/2) alpha > b log_2 3`.
This claim supplies a self-contained proof at the strictly sharper
golden-ratio threshold `phi * alpha > b log_2 3` together with the
explicit linear-in-precision rational height floor.

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review is
filed under the verification contract, and no Lean declaration covers
the claim.

**Area frame.**
[[theory/g2_divergence/_index|The g2_divergence chapter frames 2-adic irrationality criteria and height floors for Collatz orbit tails]].

**Dependency roles.** No corpus claim or external theorem is consumed.

**Comparison-only references.** `L774`, `L1206`, `L9960`, and `L9400`
are named as comparison targets only; no proof step consumes them.

## How to verify

Read [the proof page](_proof.md), then run the exact verification
driver from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13592_golden_ratio_rectangular_tschakaloff_pade/evidence/main.py
```

Both default and `--quick` runs complete in under two seconds and check
256-bit `flint.arb` threshold inequalities together with exact rational
and integer Padé vanishing, remainder valuations, clearing multipliers,
oddness of `Q_hat_k`, and norm bounds across seven parameter families.

## Roadmap

- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] Kernel formalization of the rectangular Padé construction (tier 2)
