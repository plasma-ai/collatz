---
name: theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors
desc: |
  Zero-import rational-slope floors for sparse-even shortcut orbits of
  reduced positive odd-denominator rationals a/q under uniform finite
  grid alignment: unrestricted all-odd-q slope log_2 H > 0.21921 N
  (fine-grid fixed point alpha(2 - alpha)/3 = 0.21927295758335045129...),
  degree-16 ten-contact Hasse-derivative Pade floor log_2 H > 0.30005 N
  outside an explicit ternary projective set of density < 2^(-0.0003 h)
  (generic degree-d limit 1/(2 alpha) = 0.31546487678572871854...), and
  zero-exception floor log_2 H > 0.3025 N whenever v_3(q) >= floor(3 N / 25).
tags: []
sources: []
id: L13718
statement: |
  Let T(x) = (3x + 1)/2 (odd numerator), x/2 (even numerator) be the
  shortcut Collatz map on the positive odd-denominator rationals Z_(2),
  and set alpha = log_2 3 = 1.58496250... and H = max(a, q) for a
  reduced positive rational a/q with gcd(a, q) = 1 and q >= 1 odd.
  Suppose an orbit of length N >= 2^1000 starting from a/q has E even
  steps at indices 0 <= p_1 < ... < p_E < N and satisfies the finite
  grid alignment hypothesis: there exist integers m >= 100 with 100 | m
  and h = N / m >= 2^20 (E + log_2 N + 8) such that every even-step
  position p_i lies within h / 65536 of h * l_i for some integer
  0 <= l_i <= m. Then:
  (a) UNRESTRICTED ALL-ODD-q SLOPE: with no divisibility restriction on
  q (including 3 | q),
    log_2 H > 0.21921 N.
  Along finer grids m -> infinity with E + R + log_2 N = o(h) (where R
  is the maximum grid alignment radius), iterating the quadratic
  dual-use update yields the unrestricted liminf
    alpha (2 - alpha) / 3 = 0.21927295758335045129... .
  (b) DEGREE-16 PROJECTIVE FLOOR: put k = floor(h), and let
  E_h subset P^1(Z / 3^k Z) be the set of projective classes (depending
  only on h) on which some nonzero homogeneous binary form of degree 16
  with integer coefficients of magnitude at most 2^(0.04785 h) vanishes
  modulo 3^k. Then
    [a + q : q] not in E_h  ==>  log_2 H > 0.30005 N,
  and
    |E_h| / |P^1(Z / 3^k Z)| < 2^(-0.0003 h).
  On fine grids with E + R + log_2 N = o(h), the analogous degree-d,
  T-contact Hasse-derivative Pade construction yields generic slope
  (1 / d) (T - alpha T (T + 1) / (2 (d + 1))) outside an exponentially
  small ternary projective set, attaining limit
    1 / (2 alpha) = 0.31546487678572871854... > 0.315
  at T = floor((d + 1) / alpha) as d -> infinity.
  (c) ZERO-EXCEPTION 3-ADIC SUBFAMILY: whenever v_3(q) >= floor(3 N / 25)
  (with arbitrary odd coprime cofactor of q),
    log_2 H > 0.3025 N
  with no ternary residue exceptions.
  All three parts are wholly elementary and effective (zero external
  imports). Neither the unrestricted single-window quarter slope 0.25 N
  nor a general linear even-step floor is established here.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13534, L13555]
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/_proof|_proof]]: Complete elementary proof of L13718: self-contained linear all-odd-q
seed bound (> 0.2074 N for even m' >= 88, N' >= 2^999), dual-use
quadratic Pade recursion giving unrestricted log_2 H > 0.21921 N,
degree-16 ten-contact Hasse-derivative Pade construction and Hensel
discriminant density bound giving log_2 H > 0.30005 N outside
< 2^(-0.0003 h) projective classes, and exact 3-adic odd-step halving
giving log_2 H > 0.3025 N for v_3(q) >= floor(3 N / 25).

[[theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/evidence/_index|evidence/]]: Exact rational and 140-dps mpmath interval verification for L13718:
unrestricted linear seed bound (> 0.2074 for even m' >= 88), finite-m
quadratic dual-use cascade (> 0.21921), fine-grid fixed points,
degree-16 Hasse-derivative pigeonhole/specialization/Hensel density
bounds (> 0.30005, density < 2^(-0.0003 h)), and exact 3-adic odd-step
halving (> 0.3025).

***

**Pushes the elementary finite-grid rational-slope floor for sparse-even
shortcut orbits past `1 - alpha / 2 = 0.20751874...` to unrestricted
`log_2 H > 0.21921 N` for every odd `q >= 1`, lifts it past `0.30 N` to
`log_2 H > 0.30005 N` outside an explicit ternary projective set of
density `< 2^(-0.0003 h)` via degree-16 Hasse-derivative Pade
approximants, and proves zero-exception `log_2 H > 0.3025 N` whenever
`v_3(q) >= floor(3 N / 25)`.**

## Statement

Let `T` be the shortcut Collatz map on positive odd-denominator
rationals `a / q` (`gcd(a, q) = 1`, `q >= 1` odd), with
`alpha = log_2 3 = 1.58496250...` and `H = max(a, q)`. Suppose a
length-`N` orbit (`N >= 2^1000`) has `E` even steps at positions
`0 <= p_1 < ... < p_E < N` aligned within `h / 65536` of integer
multiples of `h = N / m`, where `m >= 100`, `100 | m`, and
`h >= 2^20 (E + log_2 N + 8)`.

- **(a) Unrestricted all-odd-`q` slope.** With no divisibility
  restriction on `q`, `log_2 H > 0.21921 N`. On fine grids with
  `E + R + log_2 N = o(h)`, iterating the quadratic dual-use update
  gives the unrestricted liminf
  `alpha (2 - alpha) / 3 = 0.21927295758335045129...`.
- **(b) Degree-16 projective floor.** Put `k = floor(h)`, and let
  `E_h subset P^1(Z / 3^k Z)` be the set of projective classes on which
  some nonzero homogeneous binary form of degree `16` with integer
  coefficients of magnitude at most `2^(0.04785 h)` vanishes modulo
  `3^k`. Then `[a + q : q] not in E_h` implies `log_2 H > 0.30005 N`,
  with density `|E_h| / |P^1(Z / 3^k Z)| < 2^(-0.0003 h)`. On fine
  grids, the degree-`d`, `T`-contact construction achieves generic
  slope `(1 / d)(T - alpha T (T + 1) / (2 (d + 1)))`, approaching
  `1 / (2 alpha) = 0.31546487678572871854... > 0.315` as `d -> infinity`.
- **(c) Zero-exception `3`-adic subfamily.** Whenever
  `v_3(q) >= floor(3 N / 25)`, `log_2 H > 0.3025 N` unconditionally
  with zero ternary residue exceptions.

The complete proof is on [the proof page](_proof.md).

## What it says

For a positive rational `a / q` whose `N`-step shortcut orbit has very
few even steps aligned to a coarse grid of step `h = N / m`, the
`2`-adic orbit identity writes `Z + S(1) in 2^N Z_(2)` where
`Z = B_0 (a + q) / q` and `S` is a sparse polynomial in
`W_j = (2 / 3)^(floor(h j))`. Linear Pade approximants cap the
unrestricted rational slope near `1 - alpha / 2 = 0.20751874...`.

In clause (a), after proving a self-contained linear Padé seed floor
`log_2 H > 0.2074 N` for all odd denominators `q >= 1` (valid down to
even `m' >= 88`, `N' >= 2^999`), a quadratic approximant
`F(X, Y) = P_2(X) Y^2 + P_1(X) Y + P_0(X)` of uniform `X`-degree `<= D`
(with `P_1 = L - (2 P_2 S)_{< t}` and `P_0 = -(P_1 S + P_2 S^2)_{<= D}`)
uses the smallest nonzero `X`-index `j_0` of `P_2` twice: real
first-digit dominance bounds `x = N^(-1) log_2 Z` upward in `j_0 - t`,
while odd reduced-denominator divisibility of `3^(floor(h D)) P_2(1) / 2^(floor(h j_0))`
bounds `y = N^(-1) log_2 q` upward in `D - j_0`. The weighted sum
`(alpha / delta) x + y` eliminates `j_0` identically even when `3 | q`,
lifting the unrestricted all-odd-`q` slope strictly past `0.21921 N`
and approaching the fixed point `alpha (2 - alpha) / 3`.

In clause (b), passing to degree `d = 16` with `T = 10` Hasse
derivatives produces a nonzero polynomial vanishing at `(1, -Z)` once
`H <= 2^(0.30005 N)`. Reducing the highest `X`-index modulo `3^k`
forces `[a + q : q]` to be a root of a low-height degree-16 binary
form modulo `3^k`; Lagrange interpolation, Sylvester discriminant
bounds, and Hensel lifting show that such classes occupy density less
than `2^(-0.0003 h)`.

In clause (c), when `3 | q`, every odd shortcut step strictly halves
`a + q` while dropping `v_3(q)` by `1`, so `v_3(q) >= floor(3 N / 25)`
contracts the entrance height before applying the self-contained
linear grid bound (`m' = 0.88 m >= 88`, `N' >= 2^999`), clearing
`0.3025 N` with zero residue exceptions.

## What it does not give

- **No unrestricted `0.25 N` single-window slope.** Clause (b) exceeds
  `0.30 N` outside `< 2^(-0.0003 h)` ternary projective classes, while
  unconditional elimination of those residual ternary classes requires
  coupling the `2`-adic orbit congruence directly with the degree-16
  `3`-adic congruence.
- **No general linear even-step floor.** All three clauses operate
  under the sparse-even grid alignment regime inherited from
  [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]]
  and
  [[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555]].

## What was on file and what is new

[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]]
and
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555]]
established the local `0.2001` slope floor for integers and positive
odd-denominator rationals with small denominator. This card breaks
unrestricted all-odd-`q` rational slopes past `1 - alpha / 2` to
`0.21921 N`, introduces the degree-16 Hasse-derivative projective floor
`0.30005 N` (density `< 2^(-0.0003 h)`), and proves the zero-exception
`0.3025 N` floor for `v_3(q) >= floor(3 N / 25)`.

## Standing

Proved, tier 0: author-recorded by Plasma AI, wholly elementary and
zero-import. No independent review is filed under the verification
contract, and no Lean declaration covers the claim.

**Area frame.**
[[theory/g2_divergence/_index|The g2_divergence chapter frames effective height and even-step floors for shortcut orbits]].

**Dependency roles.**

- [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]]
  supplies the coarse-grid polynomial encoding of sparse-even shortcut
  orbits in `Z_(2)`.
- [[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555]]
  supplies the odd-denominator rational extension of the local
  sparse-even polynomial framework.

## How to verify

Read [the proof page](_proof.md), then run the verification driver from
the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/evidence/main.py
```

Both default and `--quick` runs complete in under two seconds using
exact rational arithmetic and 140-dps `mpmath.iv` interval arithmetic.

## Roadmap

- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] Couple the `2`-adic orbit congruence and `3`-adic degree-16
      congruence to remove the `< 2^(-0.0003 h)` exceptional set
