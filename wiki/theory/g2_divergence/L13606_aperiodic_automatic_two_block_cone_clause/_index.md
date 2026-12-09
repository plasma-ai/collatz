---
name: theory/g2_divergence/L13606_aperiodic_automatic_two_block_cone_clause
desc: |
  Zero-import aperiodic automatic two-block cone-clause height floors
  (not even L328) in unconditional additive-B' form for arbitrary
  modulus P' >= 1 and standard modulus P' = d M, covering general
  non-rational rank-1 b-Mahler sequences and explicit certified floors
  for Thue-Morse (r >= 15/25), Period-Doubling (r >= 29/49), and
  Regular Paperfolding (r >= 81/160).
tags: []
sources: []
id: L13606
statement: |
  Fix q = 2/3, alpha = log_2 3, delta = alpha - 1, 0 < w <= 1/10, and
  integers d, d', M >= 100 with M <= 5 d' <= w d (d >= 5000,
  beta = w d <= d/10, P = d M >= 500000, B' = beta + ceil(log_2(M + 2)) + 2).
  Let (Z, S) be a cone-clause candidate of modulus P' >= 1 (z = log_2 Z)
  whose polynomial S consists of r blocks indexed 0 <= m <= r - 1 with
  shift stride (f, q') (f, q' >= 1), base origin (a, u) (a, u >= 0;
  A = d a, s = d' u, k = d f, t = d' q', v = 2^t q^k = 2^(k+t)/3^k),
  and two nonempty base blocks B_0, B_1 with first exponents in
  [a, a + f], second exponents in [u, u + q'), and distinct values
  U_0 != U_1 at (q^d, 2^(d')), such that: for 0 <= m <= r - 2, block m
  is the (m f, m q')-shift of B_(w_m) (w_m = 0 if f_m = a_0 and 1 if
  f_m = a_1, relabeled so f_0 = a_0 and m_1 = min{m >= 1 : f_m != f_0});
  block r - 1 has all weights >= A + s + (r - 1)(k + t) and first
  exponents <= a + r f; and every term of block r - 2 has first
  exponent <= P'/d.
  (a) EXPLICIT FLOORS FOR TM, PD, AND PF: put Lambda(r) = log_2(r/4 + 6)
  (so Lambda(r) < log_2(M + 2) for r <= M + 2, M >= 100). For every
  modulus P' >= 1 and every r >= r_min,
  P' <= c_1 z + c_0 (B' + Lambda(r)) (arbitrary A, s >= 0) and
  P' <= c_0 (z + B' + Lambda(r)) (A = s = 0),
  yielding at standard modulus P' = P that z > h_gen P (arbitrary A, s)
  and z > h_0 P (A = s = 0), with certified constants:
  (1) Thue-Morse, v >= 1, r >= 15: c_0 <= 16.75, c_1 <= 28.45,
  h_gen = 0.0345, h_0 = 0.0586; all v, r >= 25: c_0 <= 85.05,
  c_1 <= 135.80, h_gen = 0.0067, h_0 = 0.0107;
  (2) Period-Doubling, v >= 1, r >= 29: c_0 <= 12.76, c_1 <= 21.21,
  h_gen = 0.0465, h_0 = 0.0773; all v, r >= 49: c_0 <= 63.86,
  c_1 <= 102.22, h_gen = 0.0091, h_0 = 0.0146;
  (3) Regular Paperfolding, v >= 1, r >= 81: c_0 <= 129.44,
  c_1 <= 208.14, h_gen = 0.0041, h_0 = 0.0066; all v, r >= 160:
  c_0 <= 379.28, c_1 <= 602.15, h_gen = 0.0010, h_0 = 0.0016.
  (b) GENERAL RANK-1 b-MAHLER CONE-CLAUSE FLOOR: for any non-rational
  integer formal power series F(x) = sum_(m>=0) f_m x^m (f_m in
  {a_0, a_1}, a_0 != a_1) satisfying D(x) F(x) = N(x) + E(x) F(x^b)
  (b >= 2, D, N, E in Z[x], E != 0, 2 nmid D(0), 2 nmid tilde E(0)),
  there exist explicit constants r_0(F) >= m_1 + 2, c_0(F), c_1(F) > 0,
  and Lambda_F(r) = O_F(log r) such that for all r >= r_0(F) and all
  P' >= 1, P' <= c_1(F) z + c_0(F)(B' + Lambda_F(r)) (arbitrary A, s)
  and P' <= c_0(F)(z + B' + Lambda_F(r)) (A = s = 0); at P' = d M,
  z >= P / (2 c_1(F)) (and >= P / (2 c_0(F)) for A = s = 0) for all
  M >= M_1(F). [map: cone-clause lattice sums]
status: proved
tier: 0
depends_on: []
created: 2026-12-07T09:42:30Z
updated: 2026-12-09T08:08:24Z
---

# theory/g2_divergence/L13606_aperiodic_automatic_two_block_cone_clause

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13606_aperiodic_automatic_two_block_cone_clause/_proof|_proof]]: Self-contained proof of L13606: two-block cone-clause bounds with
Delta_U control for v < 1, exact 2^(A+s)-preserving reduction,
inlined Mahler-Padé lifts, and Case 1 / Subcase 2a / Subcase 2b
universal certification across all r >= r_min.

[[theory/g2_divergence/L13606_aperiodic_automatic_two_block_cone_clause/evidence/_index|evidence/]]: Exact rational certification of all Case 1 and Case 2 bounds (both
v >= 1 and v < 1) for L13606 across r in [r_min, 2000] plus monotone
r >= 2001 tail bounds, Lambda(r) check, and synthetic critical-density
Thue-Morse two-block cone-clause verification.

***

**Zero-import (`depends_on: []`, not even `L328`) aperiodic automatic
two-block cone-clause height floors at all densities (including critical
density `c_0 = 0.369070...`) in unconditional additive-`B'` form for
arbitrary modulus `P' >= 1`, with explicit certified constants for
Thue–Morse, Period-Doubling, and Regular Paperfolding.**

## Statement

Keep the cone-clause parameters (`0 < w <= 1/10`, `d, d', M >= 100`,
`M <= 5 d' <= w d`, `beta = w d`, `P = d M >= 500000`,
`B' = beta + ceil(log_2(M + 2)) + 2`). Let `(Z, S)` be a cone-clause
candidate of modulus `P' >= 1` (`z = log_2 Z`) formed by `r` shifted
blocks of two nonempty base blocks `B_0, B_1` with distinct values
`U_0 != U_1` at `(q^d, 2^(d'))`, base origin `(a, u)`, stride `(f, q')`
(`A = d a`, `s = d' u`, `k = d f`, `t = d' q'`, `v = 2^t q^k`),
arranged along `w_m in {0, 1}` (`0 <= m <= r - 2`, relabeled so
`w_0 = 0` and `m_1 = min{m >= 1 : w_m = 1}`), block `r - 1` of weights
`>= A + s + (r - 1)(k + t)` and first exponents `<= a + r f`, and every
term of block `r - 2` having first exponent `<= P'/d`.

- **(a) Explicit TM, PD, and PF floors.** With
  `Lambda(r) = log_2(r/4 + 6)`, every modulus `P' >= 1` and `r >= r_min`
  satisfies `P' <= c_1 z + c_0 (B' + Lambda(r))` (arbitrary `A, s >= 0`)
  and `P' <= c_0 (z + B' + Lambda(r))` (`A = s = 0`), giving at
  standard modulus `P' = P`:

| Sequence | Regime | `r_min` | `c_0` (`<=`) | `c_1` (`<=`) | Std `z/P >` (gen) | Std `z/P >` (`A = 0`) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| Thue–Morse | `v >= 1` (`t >= delta k`) | 15 | 16.75 | 28.45 | 0.0345 | 0.0586 |
| Thue–Morse | all `v` | 25 | 85.05 | 135.80 | 0.0067 | 0.0107 |
| Period-Doubling | `v >= 1` (`t >= delta k`) | 29 | 12.76 | 21.21 | 0.0465 | 0.0773 |
| Period-Doubling | all `v` | 49 | 63.86 | 102.22 | 0.0091 | 0.0146 |
| Regular Paperfolding | `v >= 1` (`t >= delta k`) | 81 | 129.44 | 208.14 | 0.0041 | 0.0066 |
| Regular Paperfolding | all `v` | 160 | 379.28 | 602.15 | 0.0010 | 0.0016 |

- **(b) General rank-1 `b`-Mahler cone-clause floor.** For any
  non-rational integer formal power series `F(x)` taking two distinct
  integer values and satisfying `D(x) F(x) = N(x) + E(x) F(x^b)`
  (`b >= 2`, `2 nmid D(0)`, `2 nmid tilde E(0)`), explicit constants
  `r_0(F) >= m_1 + 2`, `c_0(F), c_1(F) > 0`, and `Lambda_F(r) = O_F(log r)`
  give `P' <= c_1(F) z + c_0(F)(B' + Lambda_F(r))` (arbitrary `A, s`)
  and `P' <= c_0(F)(z + B' + Lambda_F(r))` (`A = s = 0`) for every
  `r >= r_0(F)` and every `P' >= 1`, hence `z >= P / (2 c_1(F))` at
  `P' = d M` for all `M >= M_1(F)`.

The complete proof is on [the proof page](_proof.md).

## What it says

This result breaks beyond repeated-column, repeated-block
([[theory/g2_divergence/L13602_sharp_repeated_column_and_block_cone_clause/_index|L13602]]),
and piecewise-periodic
([[theory/g2_divergence/L13603_local_carry_restart_piecewise_periodic_cone_clause/_index|L13603]])
candidates to genuinely aperiodic automatic two-block candidates at all
densities (including critical density `c_0` and `t = 0`), using only
elementary Mahler–Padé lifting (see
[[theory/g2_divergence/L13605_rank1_mahler_two_block_exclusions_and_hankel_f2/_index|L13605]])
and zero Diophantine imports. Because clauses (a) and (b) hold in
unconditional additive-`B'` form for every modulus `P' >= 1`, they plug
directly into `L13603(a)`'s Local Carry-Restart to yield linear height
floors for hybrid piecewise-(periodic or automatic) candidates.

## Standing

**Proved, tier 0.** Completely self-contained (`depends_on: []`; does
not even invoke `L328`).

## Scope

Applies to two-block cone-clause candidates driven by non-rational
rank-1 `b`-Mahler sequences with `2 nmid D(0)` and `2 nmid tilde E(0)`
and `U_0 != U_1`. Does not resolve arbitrary non-automatic cone-clause
candidates.

## Evidence

[The evidence script](evidence/main.py) certifies Case 1 and Case 2
(`v >= 1` and `v < 1`) in exact `Fraction` arithmetic across every
integer `r in [r_min, 2000]` together with the monotone `r >= 2001`
analytic tail bound, checks all 6 rows of the certified table and
`Lambda(r) < log_2(M + 2)`, and tests exact divisibility
`2^(min(P', A + s + O_j(k + t))) | I_j` and nonvanishing on a synthetic
critical-density Thue–Morse two-block candidate for both `P' > W` and
`P' < W`.

## Roadmap

- [ ] Independent adversarial verification under `docs/verification.md` for tier-1 promotion (zero-import).
- [ ] Extend aperiodic cone-clause height floors beyond rank-1 `b`-Mahler two-block sequences to arbitrary non-automatic cone-clause candidates.
