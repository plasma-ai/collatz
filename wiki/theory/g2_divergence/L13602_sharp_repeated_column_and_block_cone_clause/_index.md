---
name: theory/g2_divergence/L13602_sharp_repeated_column_and_block_cone_clause
desc: |
  Inline distinct-carries lemma and sharp repeated-column and
  repeated-block cone-clause floors from L328 alone: repeated columns
  reach z > P/6 (all r >= 1), > 0.195 P (r = 1, 2, r >= 4), > 0.239 P
  (v >= 1), and z -> 1/(1 + alpha) P (A = 0); repeated blocks slash
  r >= 17 to r >= 5 (z > 0.1270 P, and > 0.2310 P -> 1/(1 + alpha) P
  when A = s = 0) in unconditional additive-B' form.
tags: []
sources: []
id: L13602
statement: |
  Put q = 2/3, alpha = log_2 3, delta = alpha - 1, alpha_+ = 485/306,
  and delta_+ = 179/306. Fix 0 < w <= 1/10 and integers d, d', M >= 100
  with M <= 5 d' <= w d (so d >= 5000, beta = w d <= d/10,
  P = d M >= 500000). A cone-clause candidate without height at modulus
  P' >= 1 consists of an integer Z >= 1 (z = log_2 Z) and a polynomial
  S(X, Y) = sum_i c_i X^(l_i) Y^(u_i) with integers 0 < c_i <= 2^beta,
  nondecreasing 0 <= l_i <= M, strictly increasing u_i >= 0, cone
  d' u_i <= delta d l_i + z, and Z + S(q^d, 2^(d')) in 2^(P') Z_(2).
  (a) DISTINCT POSITIVE INTEGER CARRIES: without requiring the cone or
  height bound, remove terms of weight >= P', number the remaining
  columns 1, ..., R with A_i = d l_i (A_0 = 0), least weights W_i < P',
  reduced sums C_i >= 1, and partial sums Sigma_i (Sigma_0 = Z). Then
  H_0 = Z / 2^(W_1) and H_i = 3^(A_i) Sigma_i / 2^(W_(i+1)) (1 <= i < R)
  are pairwise distinct positive integers satisfying
  3^(A_i - A_(i-1)) H_(i-1) + C_i = 2^(W_(i+1) - W_i) H_i and
  3^(A_(b') - A_(a')) H_(a') / (2^(W_(b'+1) - W_(a'+1)) H_(b')) =
  1 - eps_(a',b') with 0 < eps_(a',b') < R 2^(-9d/10) (0 <= a' < b' < R).
  (b) SHARP REPEATED-COLUMN FLOOR: for a standard-modulus (P' = P)
  candidate whose columns lie at a + i f (0 <= i < r, a >= 0, f >= 1,
  r >= 1) with equal reduced sum C > 0 and second exponents in
  [u + i q', u + (i + 1) q') for 0 <= i <= r - 2 and >= u + (r - 1) q'
  at i = r - 1 (putting A = d a, k = d f, s = d' u, t = d' q',
  v = 2^t q^k, B = beta + 2): (1) z > P/6 for all r >= 1 (> 0.1717 P
  at r = 3, > 0.195 P for r = 1, 2 and all r >= 4); (2) z > 0.239 P for
  v >= 1 and all r >= 2; (3) for A = 0, z > 0.3858 P (r = 2),
  z > 0.2388 P (r = 3), and z > (1 - c(r) B/P - (log_2 r)/P) P / c(r)
  with c(r) = 1 + alpha (r - 1)/(r - 1 - alpha) for all r >= 4
  (> 0.3410 P for r >= 10, > 0.3653 P for r >= 20, approaching
  1/(1 + alpha) P).
  (c) SHARP REPEATED-BLOCK FLOOR (r >= 5): put B' = beta + 2 +
  log_2(M + 1). Let S consist of r >= 5 shifted copies of a nonempty
  block B (minimum exponents (a, u), first exponents in [a, a + f],
  second exponents in [u, u + q'), last copy nonempty with a term of
  first exponent <= P'/d). With c_1(r) = 1 + alpha_+ +
  alpha_+^2 r / (r - 1 - alpha_+), c_0(r) = 1 + alpha_+ r / (r - 1 - alpha_+),
  and C_B(r) = max(c_0(r), 2 / (1 - 2 alpha_+/(r - 1))): for any modulus
  P' >= 1, P' <= c_1(r) z + C_B(r) B' (arbitrary A, s >= 0) and
  P' <= c_0(r) z + C_B(r) B' (A = s = 0). At standard modulus P' = P:
  z > 0.1270 P (r = 5), > 0.1420 P (r = 6), > 0.1796 P (r = 17), and for
  A = s = 0, z > 0.2310 P (r = 5), > 0.2626 P (r = 6), > 0.3474 P
  (r = 17), approaching 1/(1 + alpha) P. [map: cone-clause lattice sums]
status: proved
tier: 0
depends_on: [L328]
created: 2026-12-07T09:42:30Z
updated: 2026-12-09T08:08:24Z
---

# theory/g2_divergence/L13602_sharp_repeated_column_and_block_cone_clause

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13602_sharp_repeated_column_and_block_cone_clause/_proof|_proof]]: Proof of L13602: inline distinct-carries lemma via L328, sharp
repeated-column floor up to h_crit = 1/(1 + alpha), and complete
repeated-block floor for r >= 5 in additive-B' form.

[[theory/g2_divergence/L13602_sharp_repeated_column_and_block_cone_clause/evidence/_index|evidence/]]: Exact integer, rational, and 256-bit arb checks for L13602: L328
distinct-carries and L_0 != 0 thresholds, exact carry recurrence,
and all certified repeated-column and repeated-block height floors
across r in {2, 3, 4, 5, 6, 8, 10, 17, 20, 30, 100}.

***

**Sharp repeated-column and repeated-block cone-clause height floors
depending solely on `L328` (Tier 1): raising repeated columns from
`1/8` up to the sharp critical threshold `h_crit = 1/(1 + alpha) =
0.386852...` (at `A = 0`) and slashing repeated blocks from `r >= 17`
down to `r >= 5` in unconditional additive-`B'` form.**

## Statement

Keep `q = 2/3`, `alpha = log_2 3`, `delta = alpha - 1`, `0 < w <= 1/10`,
integers `d, d', M >= 100` with `M <= 5 d' <= w d` (`d >= 5000`,
`beta = w d <= d/10`, `P = d M >= 500000`), and cone-clause candidates
`(Z, S)` without height at modulus `P' >= 1` (`z = log_2 Z`,
`B = beta + 2`, `B' = beta + 2 + log_2(M + 1)`).

- **(a) Distinct positive integer carries.** Without the cone or height
  bound, removing terms of weight `>= P'` yields pairwise distinct
  positive integer carries `H_0, ..., H_(R-1)` obeying
  `3^(A_i - A_(i-1)) H_(i-1) + C_i = 2^(W_(i+1) - W_i) H_i` and
  `3^(A_(b') - A_(a')) H_(a') / (2^(W_(b'+1) - W_(a'+1)) H_(b')) = 1 - eps_(a',b')`
  with `0 < eps_(a',b') < R 2^(-9d/10)`.
- **(b) Sharp repeated-column floor.** At `P' = P`: `z > P/6` for all
  `r >= 1` (`> 0.1717 P` at `r = 3`, `> 0.195 P` for `r = 1, 2` and all
  `r >= 4`, approaching `1/(1 + alpha + alpha^2) = 0.196191...`);
  `z > 0.239 P` for `v >= 1` and `r >= 2` (approaching
  `1/(1 + 2 alpha) = 0.239812...`); and for `A = 0`, `z > 0.3858 P`
  (`r = 2`), `z > 0.2388 P` (`r = 3`), `z > 0.3410 P` (`r >= 10`),
  `z > 0.3653 P` (`r >= 20`), approaching
  `h_crit = 1/(1 + alpha) = 0.386852...`
- **(c) Sharp repeated-block floor (`r >= 5`).** For `r >= 5` shifted
  copies of a nonempty block `B` at any modulus `P' >= 1` (last copy
  containing a term of first exponent `<= P'/d`),
  `P' <= c_1(r) z + C_B(r) B'` (arbitrary `A, s >= 0`) and
  `P' <= c_0(r) z + C_B(r) B'` (`A = s = 0`), with `c_1, c_0, C_B` as
  in the frontmatter. At `P' = P`: `z > 0.1270 P` (`r = 5`),
  `> 0.1420 P` (`r = 6`), `> 0.1796 P` (`r = 17`), and for `A = s = 0`,
  `z > 0.2310 P` (`r = 5`), `> 0.2626 P` (`r = 6`), `> 0.3474 P`
  (`r = 17`), approaching `1/(1 + alpha) P`.

The complete proof is on [the proof page](_proof.md).

## What it says

This card formally establishes and strictly sharpens the unfiled report
[[research/g2_divergence/growth_ceiling_l984/cone_clause_repeated_columns|on repeated columns and blocks]].
In clause (c), handling overlapping boundary columns `a_min + f`
explicitly cuts the equal-carry contradiction weight from `3(k + t)` to
`2(k + t)`, slashing the minimum copy count from `r >= 17` to `r >= 5`
and placing the bound in an unconditional additive-`B'` form ready for
[[theory/g2_divergence/L13603_local_carry_restart_piecewise_periodic_cone_clause/_index|L13603]]'s
Local Carry-Restart. Because free-coefficient cone-clause candidates
exist at every `h > 1/(1 + alpha)`, the `A = 0` limit `1/(1 + alpha)`
is sharp.

## Standing

**Proved, tier 0.** Consumes solely
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]]
(no Matveev import and no dependency on any unfiled research page).

## Scope

This card proves the cone clause only for repeated-column and
repeated-block candidates; piecewise-periodic `s`-block candidates are
treated on
[[theory/g2_divergence/L13603_local_carry_restart_piecewise_periodic_cone_clause/_index|L13603]],
and aperiodic automatic two-block candidates on
[[theory/g2_divergence/L13606_aperiodic_automatic_two_block_cone_clause/_index|L13606]].
The general cone clause remains open.

## Evidence

[The evidence script](evidence/main.py) verifies all `L328` thresholds
at `d, k >= 5000`, exact integer carry recurrences, and every certified
rational height floor of clauses (b) and (c) across
`r in {2, 3, 4, 5, 6, 8, 10, 17, 20, 30, 100}`.

## Roadmap

- [ ] Independent adversarial verification under `docs/verification.md` for tier-1 promotion (consuming `L328` only).
- [ ] Extend cone-clause height floors beyond repeated, piecewise-periodic ([[theory/g2_divergence/L13603_local_carry_restart_piecewise_periodic_cone_clause/_index|L13603]]), and automatic two-block ([[theory/g2_divergence/L13606_aperiodic_automatic_two_block_cone_clause/_index|L13606]]) structures toward the general cone clause.
