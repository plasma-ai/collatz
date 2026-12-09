---
name: theory/g2_divergence/L13724_explicit_substitution_height_slopes_and_stretched_exponential_floors
desc: |
  Wholly zero-import height slopes for substitution and
  stretched-exponential Collatz gap itineraries: computable effective slope
  for every uniform and growing primitive substitution, Two-Place
  Nonvanishing Lemma and universal slope >= 1/(2 log_2 3) =
  0.315464876785... > 3/10 for all two-state uniform substitutions,
  explicit slopes for Rudin-Shapiro and Baum-Sweet (>= 20019/90200
  joint, > 1/4 fixed gaps), all-difference Paperfolding (> 1/6),
  Leech (> 1/10, > 3/50), Fibonacci (> 7/25), and Tribonacci (> 1/6),
  co-countable transcendence and knife-edge theta = 1/2 irrationality
  and slope > 1/16 for floor(exp(4 sqrt(j))), plus adaptive
  polynomial-filter obstruction and exact 2^20-depth lattice certificates for j^3
  and unscaled theta = 1/2, 1/3.
tags: []
sources: []
id: L13724
statement: |
  Let a_0/q (gcd(a_0, q) = 1, q >= 1 odd, H = max(a_0, q)) be a
  positive rational follower of a shortcut Collatz gap itinerary
  (d + r_(w_t))_(t < e) of physical length N (with alpha = log_2 3,
  delta = alpha - 1, z = 2/3). All four clauses are wholly zero-import
  elementary:
  (a) EFFECTIVE GENERAL AND UNIVERSAL TWO-STATE SUBSTITUTION SLOPES:
  (i) For any k-state uniform substitution of length B >= 2 (L = 1) or
  growing primitive substitution of max length B >= 2 (L = B^(2^(k^2)))
  with any letter coding and bounded gap offsets, a terminating finite
  rational search computes n(k, L) < infinity with
    liminf_(d, e -> infinity) (log_2 H) / N >= 1 / (100 B L n(k, L)^3).
  (ii) Two-Place Nonvanishing Lemma and universal two-state bound: for
  every two-state uniform substitution (B >= 2, arbitrary fixed gap
  offsets, including Thue-Morse, Period-Doubling, and Mephisto Waltz),
    liminf_(d, e -> infinity) (log_2 H) / N >= 1 / (2 alpha)
      = 0.315464876785... > 3/10.
  (b) EXPLICIT NAMED SUBSTITUTION SLOPES:
  (i) Rudin-Shapiro and Baum-Sweet: joint-limit slope >= 20019/90200 =
  0.221940133037... > 11/50; at fixed gaps g_0, g_1 >= 8 with limiting
  mean gap g_bar <= 15, slope >= 1/4 + 249920/(12000 * 15 * 1800) =
  0.250771358024... > 1/4.
  (ii) Regular paperfolding: liminf_(d, e -> infinity) (log_2 H)/N > 1/6
  for every fixed gap difference r_1 - r_0 (odd, even, and zero, where
  r_1 = r_0 yields slope 1).
  (iii) In the joint limit d, e -> infinity: Leech obeys > 1/10
  (mixed-parity offsets) and > 3/50 (arbitrary offsets); Fibonacci
  obeys >= 0.287156163619... > 7/25; Tribonacci obeys
  >= 0.172223903080... > 1/6.
  (c) STRETCHED EXPONENTIALS AND KNIFE-EDGE theta = 1/2 IRRATIONALITY:
  for p_j(theta) = floor(exp(j^theta)) and x_2(theta) = -1 - sum_(j >= 0)
  3^j z^(p_j(theta)) in Z_2,
  (i) x_2(theta) is transcendental over Q for all but countably many
  theta in (0, 1); for Lebesgue-almost every theta in (0, 1) and every
  A > 1/theta, signed rational followers obey log_2 H >>_(theta, A)
  N / (ln N)^A; and an explicit nested-interval algorithm defines a
  computable transcendental theta_* in (1/4, 1/3).
  (ii) At knife-edge theta = 1/2 with p_j = floor(exp(4 sqrt(j))),
  x_2 is irrational over Q, signed rational followers obey
  liminf ((ln N) log_2 H)/N >= alpha, and positive rational followers
  obey liminf (log_2 H)/N > 1/16.
  (d) ORDINARY CUBES OBSTRUCTION AND EXACT 2^20-DEPTH LATTICE BOUNDS:
  (i) Under F = sum_(j >= 0) 3^j z^(j^3) in Q, every adaptive bounded-
  bidegree polynomial filter P_t(U, Y_t) (coeff bit height o(t^2),
  Y-degree b >= 1) obeys v_2, v_3 = O(t^2) while log_2 |P_t| =
  b delta t^3 + O(t^2).
  (ii) For every integer 1 <= N <= 2^20 = 1,048,576, every signed
  reduced rational a/b (b odd, H = max(|a|, |b|)) matching x_2 mod 2^N
  satisfies 2 log_2 H > N - C with exact minimal integer constants
  C = 19 (p_j = j^3, sharp at N = 127464), C = 21 (floor(exp(sqrt(j))),
  sharp at N = 548463), and C = 20 (floor(exp(j^(1/3))), sharp at
  N = 34122).
  Irrationality of the three unscaled sequences j^3, floor(exp(sqrt(j))),
  and floor(exp(j^(1/3))) remains open.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13534, L13555]
created: 2026-12-08T14:55:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13724_explicit_substitution_height_slopes_and_stretched_exponential_floors

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13724_explicit_substitution_height_slopes_and_stretched_exponential_floors/_proof|_proof]]: Complete zero-import proof of L13724: terminating finite search for
effective general substitution slopes, Two-Place Nonvanishing Lemma
and universal two-state slope >= 1/(2 log_2 3), double-contact cubic
Pade for Rudin-Shapiro and Baum-Sweet, all-difference Paperfolding
via (3^|m| + 2^|m|) divisibility, Leech/Fibonacci/Tribonacci slopes,
stretched-exponential transcendence and knife-edge floor(exp(4 sqrt(j)))
irrationality, adaptive cube-filter obstruction, and 2^20-depth
lattice certificates.

[[theory/g2_divergence/L13724_explicit_substitution_height_slopes_and_stretched_exponential_floors/evidence/_index|evidence/]]: Exact rational and 110-dps mpmath interval verification for L13724:
two-state 1/(2 log_2 3) and telescoping controls, Rudin-Shapiro,
Baum-Sweet, Paperfolding, Leech, Fibonacci, and Tribonacci slopes and
finite-field rank certificates, knife-edge floor(exp(4 sqrt(j))) gates,
and exact 2-adic lattice reduction through N = 2048 (default) and
full 2^20 depth (--full-certificates) for j^3, floor(exp(sqrt(j))),
and floor(exp(j^(1/3))).

***

**Establishes wholly zero-import height slopes across substitution and
stretched-exponential Collatz gap itineraries: an effective computable
slope for every uniform and growing primitive substitution, the
universal slope `>= 1/(2 log_2 3) = 0.315464876785... > 3/10` for all
two-state uniform substitutions, explicit slopes for Rudin–Shapiro,
Baum–Sweet (`>= 20019/90200` joint, `> 1/4` fixed gaps), all-difference
Paperfolding (`> 1/6`), Leech, Fibonacci (`> 7/25`), and Tribonacci
(`> 1/6`), knife-edge `theta = 1/2` irrationality and slope `> 1/16`
for `floor(exp(4 sqrt(j)))`, and exact `2^20`-depth lattice bounds for
ordinary cubes `j^3` and unscaled `theta = 1/2, 1/3`.**

## Statement

All four clauses below are proved by wholly zero-import elementary
methods for positive (and where stated, signed) odd-denominator
rational followers `a_0 / q` (`H = max(|a_0|, q)`):

- **(a) Effective general and universal two-state substitution slopes.**
  A terminating finite rational search computes `n(k, L) < infinity`
  giving `liminf (log_2 H)/N >= 1 / (100 B L n(k, L)^3)` for every
  `k`-state uniform (`L = 1`) or growing primitive (`L = B^(2^(k^2))`)
  substitution with any letter coding and bounded offsets. Via the
  Two-Place Nonvanishing Lemma, every two-state uniform substitution
  (`B >= 2`, arbitrary fixed gap offsets) satisfies
  `liminf (log_2 H)/N >= 1 / (2 log_2 3) = 0.315464876785... > 3/10`.
- **(b) Explicit named substitution slopes.** Rudin–Shapiro and
  Baum–Sweet obey `>= 20019/90200 = 0.221940133037... > 11/50` in the
  joint limit and `>= 0.250771358024... > 1/4` at fixed gaps `>= 8`
  with mean gap `<= 15`. In the joint limit `d, e -> infinity`,
  regular paperfolding obeys `> 1/6` for every fixed gap difference
  (odd, even, and zero); Leech obeys `> 1/10` (mixed-parity) and
  `> 3/50` (arbitrary); Fibonacci obeys `>= 0.287156163619... > 7/25`;
  Tribonacci obeys `>= 0.172223903080... > 1/6`.
- **(c) Stretched exponentials and knife-edge `theta = 1/2`.** For
  `p_j(theta) = floor(exp(j^theta))`, `x_2(theta)` is transcendental
  for all but countably many `theta in (0, 1)`, almost every `theta`
  obeys `log_2 H >>_(theta, A) N / (ln N)^A` (`A > 1/theta`), and a
  computable transcendental `theta_* in (1/4, 1/3)` is explicitly
  constructed. At `p_j = floor(exp(4 sqrt(j)))`, `x_2` is irrational,
  signed followers obey `liminf ((ln N) log_2 H)/N >= log_2 3`, and
  positive followers obey `liminf (log_2 H)/N > 1/16`.
- **(d) Ordinary cubes obstruction and exact `2^20`-depth lattice
  bounds.** Adaptive bounded-bidegree polynomial filters `P_t(U, Y_t)`
  on `F = sum 3^j z^(j^3)` have `v_2, v_3 = O(t^2)` against real size
  `b delta t^3 + O(t^2)`. For every `1 <= N <= 2^20`, signed reduced
  rationals matching `x_2 mod 2^N` satisfy `2 log_2 H > N - C` with
  exact minimal `C = 19` (`j^3`), `C = 21` (`floor(exp(sqrt(j)))`),
  and `C = 20` (`floor(exp(j^(1/3)))`).

The complete proof is on [the proof page](_proof.md).

## What it says

Clause (a) establishes both an effective general height-slope theorem
for arbitrary uniform and growing primitive substitutions and the
Two-Place Nonvanishing Lemma (using Hensel lifting and resultants at
places `2` and `infinity`), which immediately lifts every two-state
uniform substitution to the sharp Pade limit `1 / (2 log_2 3) > 3/10`.

Clause (b) delivers explicit zero-import slopes across six classical
non-two-state substitutions, pushing Rudin–Shapiro and Baum–Sweet past
`1/4` at fixed gaps `>= 8` (`mean <= 15`) via double-contact cubic
Hasse Pade approximants and removing the odd-difference parity
restriction on regular paperfolding via `(3^|m| + 2^|m|)` divisibility.

Clauses (c) and (d) map the stretched-exponential and polynomial-site
frontier: proving co-countable transcendence below `theta = 1/2`,
explicit irrationality and linear positive slope `> 1/16` at the
knife-edge `floor(exp(4 sqrt(j)))`, an asymptotic obstruction to
bounded-degree polynomial filters for ordinary cubes `j^3`, and exact
`2^20`-depth `2`-adic lattice bounds with sharp minimal constants.

## What it does not give

- **No irrationality for unscaled `j^3`, `floor(exp(sqrt(j)))`, or
  `floor(exp(j^(1/3)))`.** Clause (d) proves the `2^20`-depth finite
  lattice bounds and explains why bounded-degree adaptive filters
  cannot close `j^3` asymptotically.
- **No joint-limit `> 1/4` slope for Rudin–Shapiro or Baum–Sweet.**
  The `O(D)` coefficient height of `B / A` prevents applying the
  Two-Place Nonvanishing Lemma directly.

## What was on file and what is new

[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]]
and
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555]]
supplied the general squared-log floor and rational-follower framework.
This card delivers wholly zero-import linear height slopes for general
substitutions, universal `1/(2 log_2 3)` for all two-state uniform
substitutions, explicit slopes for six named substitutions, knife-edge
`floor(exp(4 sqrt(j)))` irrationality, and exact `2^20`-depth lattice
bounds for `j^3` and unscaled `theta = 1/2, 1/3`.

## Standing

Proved, tier 0: author-recorded by Plasma AI, wholly zero-import
elementary. No independent review is filed under the verification
contract, and no Lean declaration covers the claim.

**Area frame.**
[[theory/g2_divergence/_index|The g2_divergence chapter frames effective height slopes for structured Collatz gap itineraries]].

**Dependency roles.**

- [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]]
  and
  [[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555]]
  supply the shortcut orbit and odd-denominator rational-follower
  conventions.

## How to verify

Read [the proof page](_proof.md), then run the verification driver from
the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13724_explicit_substitution_height_slopes_and_stretched_exponential_floors/evidence/main.py
```

Default and `--quick` runs complete in under three seconds; pass
`--full-certificates` to replay the full finite-field polynomial-kernel
sweeps and all three `2^20`-depth lattice certificates (~65 seconds).

## Roadmap

- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] Extend Two-Place Nonvanishing or multi-channel methods to push
      Rudin–Shapiro and Baum–Sweet past `1/4` in the joint limit
