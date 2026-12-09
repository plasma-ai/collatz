---
name: theory/g2_divergence/L13604_carry_ratio_independence_and_telescoped_cone_identity
desc: |
  Quantitative carry-ratio lower bound via L591(A.4) and monotone
  zero-sum multiplicative independence via L328 alone for every
  cone-clause candidate (no periodicity assumed), plus the sparse
  2 rho-term same-stride telescoped orbit identity and exact periodic
  rational barrier proving Z in Z integrality is mandatory.
tags: []
sources: []
id: L13604
statement: |
  Keep q = 2/3, alpha = log_2 3, delta = alpha - 1, 0 < w <= 1/10, and
  integers d, d', M >= 100 with M <= 5 d' <= w d (d >= 5000,
  P = d M >= 500000). Let (Z, S) be any cone-clause candidate without
  height satisfying z = log_2 Z <= P/2 (no periodicity assumed); remove
  terms of weight >= P, number the remaining columns 1, ..., r, and let
  H_0, ..., H_(r-1) in Z_(>=1) be the carries of L13602(a).
  (a) QUANTITATIVE CARRY-RATIO FLOOR: for every 0 <= a' < b' < r,
  writing H_(a') / H_(b') = 2^x 3^y (u/v) with x, y in Z, u, v >= 1,
  gcd(u, v) = gcd(u v, 6) = 1, one has u != v and
  log_2 max(u, v) > d / (2^43 log_2(12 P)).
  (b) MONOTONE ZERO-SUM MULTIPLICATIVE INDEPENDENCE: for every integer
  1 <= K <= 2^(d/20) and any K pairs 0 <= a_m < b_m < r (repetitions
  allowed), prod_(m=1)^K (H_(a_m) / H_(b_m)) not in 2^Z 3^Z.
  (c) SAME-STRIDE TELESCOPED IDENTITY AND RATIONAL BARRIER:
  (1) Given 0 < h < 1, C > 1/h with h - 1/C >= 10^(-6), n >= 1, and
  N >= max(2^1000, C(1 + b(n))) whose first N terms of the T-orbit of n
  have rho <= (log_2 N)/200 gaps [p_g, p_g + G_g) (o_g odd and e_(g-1)
  even terms before gap g, e_0 = 0, e_g = e_(g-1) + G_g), putting
  Q = 2^20 and w = 15 * 2^(-20) via L13555 Lemma 2.1 gives m = 100 k
  (100 <= m <= 100 N^(1/5)), d = floor(N/m), R = ceil((d + 1)/Q + m) <=
  2^(-19) d, grid labels 0 <= l_g, u_g <= m (u_0 = 0), B = 12^R,
  Z = B(n + 1), and integers 1 <= c_g^+, c_g^- <= 2^(w d) such that
  Z + sum_(g=1)^rho (c_g^+ U^(l_g + u_g) V^(l_g) -
  c_g^- U^(l_g + u_(g-1)) V^(l_g)) in 2^(d m) Z_(2) with
  (U, V) = (2^d, 3^(-d)), l_g + u_g <= m, and u_g <= delta l_g + h m.
  (2) For every r >= 2 and K >= 2 with G = ceil(delta K), p = K + G,
  Delta = 2^p - 3^K > 0, the positive odd-denominator rational
  Z_rat = 2^K (2^G - 1) / Delta satisfies the exact r-gap identity
  Z_rat + sum_(g=1)^r 3^(-g K)(2^(g p) - 2^(g p - G)) =
  Z_rat (2^p / 3^K)^r in 2^(r p + K) Z_(2) with rational height
  max(b(num), b(den)) / (r p) ~ 1/r -> 0. [map: cone-clause lattice sums]
status: proved
tier: 0
depends_on: [L328, L591, L13555, L13602]
created: 2026-12-07T09:42:30Z
updated: 2026-12-09T08:08:24Z
---

# theory/g2_divergence/L13604_carry_ratio_independence_and_telescoped_cone_identity

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13604_carry_ratio_independence_and_telescoped_cone_identity/_proof|_proof]]: Proof of L13604: full sign-case analysis for L591(A.4) carry-ratio
floors, L328 monotone zero-sum multiplicative independence up to
K <= 2^(d/20), Dirichlet same-stride telescoping, and exact periodic
rational barrier.

[[theory/g2_divergence/L13604_carry_ratio_independence_and_telescoped_cone_identity/evidence/_index|evidence/]]: Exact integer/rational, 256-bit arb, and small-r LLL verification for
L13604: L591(A.4) carry-ratio constant (< 2^43), L328 monotone
independence margin at d = 5000, K = 2^(d/20), 6-orbit telescoped
identity, periodic rational barrier, and exploratory Stanley
3-AP-free LLL sanity check with planted-witness control.

***

**Quantitative carry-ratio lower bound (`log_2 max(u, v) > d / (2^43 log_2(12 P))`)
and monotone zero-sum multiplicative independence (up to `K <= 2^(d/20)`
pairs via `L328` alone) for every cone-clause candidate, paired with
the sparse `2 rho`-term same-stride telescoped orbit identity and the
exact periodic rational barrier proving `Z in Z` integrality is
structurally necessary.**

## Statement

Keep `q = 2/3`, `alpha = log_2 3`, `delta = alpha - 1`, `0 < w <= 1/10`,
and integers `d, d', M >= 100` with `M <= 5 d' <= w d` (`d >= 5000`,
`P = d M >= 500000`). Let `(Z, S)` be any cone-clause candidate without
height satisfying `z = log_2 Z <= P/2` (no periodicity assumed), remove
terms of weight `>= P`, number the remaining columns `1, ..., r`, and
let `H_0, ..., H_(r-1) in Z_(>=1)` be the carries of
[[theory/g2_divergence/L13602_sharp_repeated_column_and_block_cone_clause/_index|L13602(a)]].

- **(a) Quantitative carry-ratio floor.** For every `0 <= a' < b' < r`,
  writing `H_(a') / H_(b') = 2^x 3^y (u/v)` with `x, y in Z`,
  `u, v >= 1`, `gcd(u, v) = gcd(u v, 6) = 1`, we have `u != v` and
  `log_2 max(u, v) > d / (2^43 log_2(12 P))`.
- **(b) Monotone zero-sum multiplicative independence.** For every
  integer `1 <= K <= 2^(d/20)` and any `K` pairs `0 <= a_m < b_m < r`
  (repetitions allowed), `prod_(m=1)^K (H_(a_m) / H_(b_m)) not in 2^Z 3^Z`.
- **(c) Same-stride telescoped orbit identity and exact rational
  barrier.**
  1. For `0 < h < 1`, `C > 1/h` (`h - 1/C >= 10^(-6)`), `n >= 1`, and
     `N >= max(2^1000, C(1 + b(n)))` with `rho <= (log_2 N)/200` gaps
     in the first `N` terms of the `T`-orbit of `n`, simultaneous
     Dirichlet approximation (`L13555` Lemma 2.1, `Q = 2^20`,
     `w = 15 * 2^(-20)`) collapses the dense cone-clause polynomial to
     at most `2 rho` terms
     `Z + sum_(g=1)^rho (c_g^+ U^(l_g + u_g) V^(l_g) - c_g^- U^(l_g + u_(g-1)) V^(l_g)) in 2^(d m) Z_(2)`
     with `B = 12^R`, `Z = B(n + 1)`, `1 <= c_g^(+-) <= 2^(w d)`,
     `(U, V) = (2^d, 3^(-d))`, `l_g + u_g <= m`, and
     `u_g <= delta l_g + h m`.
  2. For every `r >= 2` and `K >= 2` (`G = ceil(delta K)`, `p = K + G`,
     `Delta = 2^p - 3^K > 0`), the positive odd-denominator rational
     `Z_rat = 2^K (2^G - 1) / Delta` satisfies the exact `r`-gap
     same-stride identity with rational height
     `max(b(num), b(den)) / (r p) ~ 1/r -> 0`.

The complete proof is on [the proof page](_proof.md).

## What it says

Clauses (a) and (b) strengthen pairwise carry distinctness (`L13602(a)`)
on **every** cone-clause candidate without assuming repetition: every
carry ratio `H_(a') / H_(b')` must carry an `{2, 3}`-free coprime part
of bit-length at least `Omega(d / log P)` (clause (a)), and no monotone
product of up to `2^(d/20)` ratios can collapse to a `{2, 3}`-unit
(clause (b), using `L328` alone). Clause (c) connects `T`-orbits with
few gaps directly to a sparse `2 rho`-term same-stride cone congruence
while demonstrating via periodic `O^K E^G` rationals that any
rational-blind Padé, Siegel, or `L13555(a)` method breaks down at
arbitrarily small height `h ~ 1/r -> 0`: exact `Z in Z` integrality is
structurally mandatory.

## Standing

**Proved, tier 0.** Consumes
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]],
[[theory/g1_tower/L591_linear_forms_import_row/_index|L591 (tier 0)]]
(specifically `L591(A.4)` for clause (a) only),
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555 (tier 0)]]
(Lemma 2.1 for clause (c.1) only), and
[[theory/g2_divergence/L13602_sharp_repeated_column_and_block_cone_clause/_index|L13602 (tier 0)]].
Clause (b) consumes only `L328` and `L13602(a)`; clause (c.2) is
self-contained.

## Scope

Clauses (a) and (b) apply to every cone-clause candidate with
`z <= P/2`, regardless of periodicity or column structure. They do not
by themselves resolve the general cone clause.

## Evidence

[The evidence script](evidence/main.py) certifies the `L591(A.4)`
constant `< 2^43` and the `L328` monotone independence threshold at
`d = 5000`, `K = 2^(d/20)` in 256-bit `flint.arb`, verifies the exact
same-stride telescoped identity on six Collatz orbits (`27, 31, 63,
127, 255, 703`), verifies the periodic rational barrier for
`r in {2, 4, 8}`, and includes an exploratory small-`r` (`d = 1`)
Stanley 3-AP-free LLL sanity check with a planted-witness positive
control.

## Roadmap

- [ ] Independent adversarial verification under `docs/verification.md` for tier-1 promotion.
- [ ] Combine the carry-ratio floor and monotone multiplicative independence with an exact `Z in Z` integrality argument to resolve the general cone clause.
