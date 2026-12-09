---
name: theory/g2_divergence/L13600_complete_bivariate_mg1_and_hybrid_bisection
desc: |
  Complete self-contained proof of fixed-entrance-10 bivariate (MG_1)
  and (MG_1^term) at threshold N >= 2^(2^80) (via root-by-root L591(A.1)
  with constant 2^51, exact rational Step 6 surpluses >= 47/500, and
  L13555(a) fallback), plus hybrid bisection (MG_k(C_k^hyb)) reducing
  entrances to C_2^hyb = 45, C_3^hyb = 79, and asymptotic base
  sqrt(1 + 10 delta) = 2.617178...
tags: []
sources: []
id: L13600
statement: |
  Let T : Z_(>=1) -> Z_(>=1) be the shortcut Collatz map, q = 2/3,
  alpha = log_2 3, delta = alpha - 1, delta_+ = 179/306 > delta,
  b(n) = floor(log_2 n) + 1, and rho_N(n) the number of gaps among the
  first N terms of the T-orbit of n.
  (a) ROOT-BY-ROOT BIVARIATE POLYNOMIAL LOWER BOUND: let d >= 1,
  1 <= G <= N, 1 <= J <= 4, D >= 1, and H >= 1 be integers with
  d D <= N and L = log_2(2 N) >= 11. Put x = q^d, y = 2^G, and let
  A(X, Y) = sum_(i=0)^D sum_(j=0)^J a_(ij) X^i Y^j in Z[X, Y] be
  nonzero with |a_(ij)| <= H and W = max{x^i y^j : a_(ij) != 0}. If
  2^G > 2 H + 1 and 3^d > H, then
  |A(x, y)| >= W (2^(-2^51 (1 + log_2 H) L) - (D + 1)(J + 1) H 2^(-d/100)).
  (b) COMPLETE BIVARIATE (MG_1) AND (MG_1^term) AT ENTRANCE 10: let
  n >= 1 and N >= max(2^(2^80), 10(1 + b(n))) be an integer. Mark one
  gap G_* of the first N terms, and optionally also exclude the terminal
  gap G_end holding T^(N-1)(n). Letting E' be the number of even terms
  among the first N terms outside G_* (and outside G_end if excluded),
  if E' <= N^(4/5) / 10^7 then rho_N(n) > L / (100 log_2 L) where
  L = log_2(2 N).
  (c) HYBRID BISECTION (MG_k(C_k^hyb)): put C_0^hyb = 5, C_1^hyb = 10,
  C_(2r)^hyb = ceil(((1 + 10 delta_+)^r (1 + 5 delta_+) - 1) / delta_+),
  and C_(2r+1)^hyb = ceil(((1 + 10 delta_+)^(r+1) - 1) / delta_+)
  (giving C_2^hyb = 45 and C_3^hyb = 79). For every k >= 2, n >= 1,
  integer N >= max(10 C_k^hyb 2^(2^80), C_k^hyb(1 + b(n))), and any k
  marked gaps of the first N terms, if the even terms E' outside those
  k gaps satisfy E' <= (N / (10 C_k^hyb))^(4/5) / 10^7, then
  rho_N(n) > L' / (100 log_2 L') with L' = log_2(2 N / (10 C_k^hyb)).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13564, L13555, L591]
created: 2026-12-07T09:42:30Z
updated: 2026-12-09T08:08:24Z
---

# theory/g2_divergence/L13600_complete_bivariate_mg1_and_hybrid_bisection

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13600_complete_bivariate_mg1_and_hybrid_bisection/_proof|_proof]]: Complete proof of L13600: root-by-root bivariate lower bound via
L591(A.1), self-contained (MG_1) and (MG_1^term) at entrance 10, and
hybrid bisection (MG_k(C_k^hyb)).

[[theory/g2_divergence/L13600_complete_bivariate_mg1_and_hybrid_bisection/evidence/_index|evidence/]]: Exact rational and 256-bit arb checks for L13600: Step 1 L591(A.1)
constants (< 2^51), exact Step 6 rational surpluses across all four
g-intervals, discrete lattice check, (MG_1^term) separation,
threshold L >= 2^80, and hybrid entrances C_2^hyb = 45, C_3^hyb = 79.

***

**A complete, self-contained proof of fixed-entrance-10 `(MG_1)` and
interior-plus-terminal `(MG_1^term)` at threshold `2^(2^80)` (lowering
the Step 1 constant from `2^100` to `2^51`), combined with `L13564(a)`
to reduce multi-gap entrances to `C_2^hyb = 45`, `C_3^hyb = 79`, and
asymptotic base `sqrt(1 + 10 delta) = 2.617178...`**

## Statement

Let `T` be the shortcut Collatz map, `q = 2/3`, `alpha = log_2 3`,
`delta = alpha - 1`, `delta_+ = 179/306`, `b(n) = floor(log_2 n) + 1`,
and `rho_N(n)` the number of gaps among the first `N` terms of `n`.

- **(a) Root-by-root bivariate lower bound.** For integers `d >= 1`,
  `1 <= G <= N`, `1 <= J <= 4`, `D >= 1`, `H >= 1` with `d D <= N`,
  `L = log_2(2 N) >= 11`, `2^G > 2 H + 1`, and `3^d > H`, any nonzero
  `A(X, Y) in Z[X, Y]` of bidegree `(D, J)` and height `<= H` satisfies
  `|A(q^d, 2^G)| >= W (2^(-2^51 (1 + log_2 H) L) - (D + 1)(J + 1) H 2^(-d/100))`,
  where `W = max{(q^d)^i (2^G)^j : a_(ij) != 0}`.
- **(b) Complete `(MG_1)` and `(MG_1^term)` at entrance `10`.** For
  `n >= 1`, `N >= max(2^(2^80), 10(1 + b(n)))`, one marked gap `G_*`,
  and optionally also the terminal gap `G_end`, if the remaining even
  terms satisfy `E' <= N^(4/5) / 10^7`, then `rho_N(n) > L / (100 log_2 L)`
  with `L = log_2(2 N)`.
- **(c) Hybrid bisection `(MG_k(C_k^hyb))`.** With `C_0^hyb = 5`,
  `C_1^hyb = 10`, and `C_(2r)^hyb`, `C_(2r+1)^hyb` as above
  (`C_2^hyb = 45`, `C_3^hyb = 79`, asymptotic base
  `sqrt(1 + 10 delta) = 2.617178... < 2.618`), for every `k >= 2`,
  `n >= 1`, `N >= max(10 C_k^hyb 2^(2^80), C_k^hyb(1 + b(n)))`, and any
  `k` marked gaps, `E' <= (N / (10 C_k^hyb))^(4/5) / 10^7` forces
  `rho_N(n) > L' / (100 log_2 L')` with `L' = log_2(2 N / (10 C_k^hyb))`.

The complete proof is on [the proof page](_proof.md).

## What it says

This card supplies a complete proof of the fixed-entrance-10 `(MG_1)`
report on
[[research/g2_divergence/growth_ceiling_l984/gap_counts|the gap-counts page]]
(inlining Steps 1, 2, 3, 5, and 6 in full, with exact rational
certification of all four Step 6 intervals and literal integer-parameter
invocation of
[[theory/g1_tower/L591_linear_forms_import_row/_index|L591(A.1)]]),
lowers the threshold from `2^(2^200)` to `2^(2^80)`, and extends the
argument simultaneously to `(MG_1^term)` (one interior marked gap plus
the terminal gap). Peeling two gaps at a time via `(MG_1^term)` cuts
the entrance constants of
[[theory/g2_divergence/L13599_elementary_multi_gap_even_step_floor/_index|L13599]]
from `C_2 = 102` to `45`, `C_3 = 404` to `79`, and asymptotic base from
`3.924812...` to `2.617178...`

## Standing

**Proved, tier 0.** Consumes
[[theory/g2_divergence/L13564_terminal_gap_even_step_floor/_index|L13564(a)]],
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555(a)]],
and
[[theory/g1_tower/L591_linear_forms_import_row/_index|L591(A.1)]]
(all tier 0).

## Scope

Fixed-entrance-10 `(MG_k)` for `k >= 2` remains open; see
[[theory/g2_divergence/L13601_multi_gap_octave_cascade_and_trivariate_obstructions/_index|L13601]]
for the double-resonance and Kronecker-defect obstructions to a direct
trivariate `(MG_2)` extension at entrance `10`.

## Evidence

[The evidence script](evidence/main.py) verifies all `L591(A.1)` Step 1
constants (`< 2^51`), exact rational Step 6 surpluses over all
subdivision vertices of the four `g`-intervals (`47/500`,
`18673/140000`, `19953/140000`, `19/100`), discrete lattice counts at
`m = 1000` (`m = 400` under `--quick`), `(MG_1^term)` gap separation
`p_end - t_1 > 0.066 N`, threshold `L >= 2^80`, and hybrid entrances
`C_2^hyb = 45`, `C_3^hyb = 79`.

## Roadmap

- [ ] Independent adversarial verification under `docs/verification.md` for tier-1 promotion (consuming `L13564(a)`, `L13555(a)`, and `L591(A.1)`).
- [ ] Overcome the double-resonance and Kronecker-defect obstructions in [[theory/g2_divergence/L13601_multi_gap_octave_cascade_and_trivariate_obstructions/_index|L13601]] to resolve fixed-entrance-10 `(MG_k)` for `k >= 2`.
