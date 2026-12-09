---
name: theory/g2_divergence/L13603_local_carry_restart_piecewise_periodic_cone_clause
desc: |
  Local Carry-Restart for arbitrary cone-clause candidates and
  unconditional piecewise-periodic s-block height floors B_1^(r_1) ...
  B_s^(r_s) (r_m >= 5) valid at any density including critical density
  c_0 = 1 - 1/log_2 3, with linear 1/s decay at critical boundaries
  and geometric recurrence in general.
tags: []
sources: []
id: L13603
statement: |
  Keep q = 2/3, alpha = log_2 3, delta = alpha - 1, alpha_+ = 485/306,
  delta_+ = 179/306, 0 < w <= 1/10, integers d, d', M >= 100 with
  M <= 5 d' <= w d (d >= 5000, beta = w d <= d/10, P = d M >= 500000),
  and B' = beta + 2 + log_2(M + 1). Let (Z, S) be any cone-clause
  candidate without height (no global periodicity assumed), remove
  terms of weight >= P, and number the remaining columns 1, ..., R
  with first exponents l_1 < ... < l_R, A_i = d l_i (A_0 = 0), least
  weights W_i = A_i + d' u_min(i), partial sums Sigma_i (Sigma_0 = Z),
  and positive integer carries H_0, ..., H_(R-1) from L13602(a).
  (a) LOCAL CARRY-RESTART: if columns i_0, ..., i_1 (1 <= i_0 <= i_1 <= R)
  form r >= 5 copies of a block B as in L13602(c) (last copy nonempty),
  put W_after = W_(i_1 + 1) if i_1 < R and W_after = P if i_1 = R,
  Delta = W_after - W_(i_0) >= 1, and tilde Z = 3^(A_(i_0) - A_(i_0 - 1))
  H_(i_0 - 1) = 3^(A_(i_0)) Sigma_(i_0 - 1) / 2^(W_(i_0)) in Z_(>=1).
  Then (tilde Z, tilde S) — shifting every term (l, u) in columns
  i_0, ..., i_1 by (-l_(i_0), -u_min(i_0)) — is a valid repeated-block
  candidate at modulus Delta with a' = u' = 0 (A' = s' = 0) and
  automatic cone preservation
  z + delta A_(i_0) - d' u_min(i_0) <= log_2 tilde Z <
  z + delta A_(i_0) - d' u_min(i_0) + B',
  whence by L13602(c),
  Delta <= c_0(r) log_2 tilde Z + C_B(r) B' <
  c_0(r)(z + delta A_(i_0) - d' u_min(i_0)) + (c_0(r) + C_B(r)) B'.
  (b) PIECEWISE-PERIODIC s-BLOCK FLOOR: if columns 1, ..., R partition
  into s >= 1 consecutive repeated-block segments B_1^(r_1), ...,
  B_s^(r_s) with r_m >= r_min >= 5 for all 1 <= m <= s, put
  c_1 = c_1(r_min), c_0 = c_0(r_min), C_B = C_B(r_min) from L13602(c)
  and lambda = 1 + c_0 delta_+. Then:
  (1) at arbitrary density,
  P < (lambda^(s-1) c_1 + (lambda^(s-1) - 1)/delta_+) z +
  (lambda^(s-1) C_B + ((lambda^(s-1) - 1)/(c_0 delta_+))(c_0 + C_B)) B',
  giving for s = 2 that z > 0.0300 P (r_min = 5) and z > 0.0555 P
  (r_min = 17);
  (2) at critical/supercritical piece boundaries
  (d' u_min(i_0^(m)) >= delta A_(i_0^(m)) for 2 <= m <= s),
  P < (c_1 + (s - 1) c_0) z + (C_B + (s - 1)(c_0 + C_B)) B',
  giving for r_min = 17 that z > 0.1176 P (s = 2), z > 0.0872 P
  (s = 3), and z > 0.0690 P (s = 4). [map: cone-clause lattice sums]
status: proved
tier: 0
depends_on: [L328, L13602]
created: 2026-12-07T09:42:30Z
updated: 2026-12-09T08:08:24Z
---

# theory/g2_divergence/L13603_local_carry_restart_piecewise_periodic_cone_clause

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13603_local_carry_restart_piecewise_periodic_cone_clause/_proof|_proof]]: Proof of L13603: Local Carry-Restart shift with automatic cone
preservation via L13602(a),(c), and exact induction for general and
critical-boundary piecewise-periodic s-block height floors.

[[theory/g2_divergence/L13603_local_carry_restart_piecewise_periodic_cone_clause/evidence/_index|evidence/]]: Exact integer, rational, and 256-bit arb checks for L13603: Local
Carry-Restart shift and cone preservation on a synthetic candidate,
zero-prefix carry-restart bounds, and exact recursive vs closed-form
piecewise-periodic s-block height floors.

***

**Local Carry-Restart for arbitrary cone-clause candidates and
unconditional piecewise-periodic `s`-block height floors
`B_1^(r_1) ... B_s^(r_s)` (`r_m >= 5`) valid at critical density
`c_0 = 1 - 1/log_2 3 = 0.369070...`, with linear `1/s` decay at
critical piece boundaries.**

## Statement

Keep the parameters of
[[theory/g2_divergence/L13602_sharp_repeated_column_and_block_cone_clause/_index|L13602]]
(`0 < w <= 1/10`, `d, d', M >= 100`, `M <= 5 d' <= w d`, `P = d M`,
`B' = beta + 2 + log_2(M + 1)`). Let `(Z, S)` be any cone-clause
candidate without height (no global periodicity assumed), remove terms
of weight `>= P`, and index the remaining columns `1, ..., R` with
`A_i = d l_i` (`A_0 = 0`), least weights `W_i = A_i + d' u_min(i)`,
partial sums `Sigma_i`, and positive integer carries `H_0, ..., H_(R-1)`
from `L13602(a)`.

- **(a) Local Carry-Restart.** If columns `i_0, ..., i_1` form `r >= 5`
  copies of a block `B` as in `L13602(c)`, set `W_after = W_(i_1 + 1)`
  (`P` if `i_1 = R`), `Delta = W_after - W_(i_0) >= 1`, and
  `tilde Z = 3^(A_(i_0) - A_(i_0 - 1)) H_(i_0 - 1) in Z_(>=1)`. Shifting
  every term `(l, u)` in columns `i_0, ..., i_1` by
  `(-l_(i_0), -u_min(i_0))` produces a valid repeated-block candidate
  `(tilde Z, tilde S)` at modulus `Delta` with `a' = u' = 0` and
  automatic cone preservation
  `z + delta A_(i_0) - d' u_min(i_0) <= log_2 tilde Z < z + delta A_(i_0) - d' u_min(i_0) + B'`,
  giving `Delta <= c_0(r) log_2 tilde Z + C_B(r) B' < c_0(r)(z + delta A_(i_0) - d' u_min(i_0)) + (c_0(r) + C_B(r)) B'`.
- **(b) Piecewise-periodic `s`-block floor.** If columns `1, ..., R`
  partition into `s >= 1` consecutive repeated-block segments
  `B_1^(r_1), ..., B_s^(r_s)` with `r_m >= r_min >= 5`, putting
  `c_1 = c_1(r_min)`, `c_0 = c_0(r_min)`, `C_B = C_B(r_min)` from
  `L13602(c)` and `lambda = 1 + c_0 delta_+`:
  1. *(General density)* `P < (lambda^(s-1) c_1 + (lambda^(s-1) - 1)/delta_+) z + (lambda^(s-1) C_B + ((lambda^(s-1) - 1)/(c_0 delta_+))(c_0 + C_B)) B'`,
     giving for `s = 2` that `z > 0.0300 P` (`r_min = 5`) and
     `z > 0.0555 P` (`r_min = 17`).
  2. *(Critical/supercritical piece boundaries,
     `d' u_min(i_0^(m)) >= delta A_(i_0^(m))` for `2 <= m <= s`)*
     `P < (c_1 + (s - 1) c_0) z + (C_B + (s - 1)(c_0 + C_B)) B'`,
     giving for `r_min = 17` that `z > 0.1176 P` (`s = 2`),
     `z > 0.0872 P` (`s = 3`), and `z > 0.0690 P` (`s = 4`).

The complete proof is on [the proof page](_proof.md).

## What it says

Clause (a) shows that any repeated block anywhere inside a general
cone-clause candidate can be isolated into an exact zero-prefix
(`a' = u' = 0`) sub-candidate whose starting integer `tilde Z` comes
directly from the previous carry `H_(i_0 - 1)` and preserves the cone
condition without any height loss. Because `L13602(c)` is proved in
unconditional additive-`B'` form (requiring no minimum weight hypothesis
on individual segments `Delta_m`), iterating clause (a) over `s`
adjacent repeated-block segments gives unconditional positive height
floors at every density — including the critical density
`c_0 = 1 - 1/log_2 3 = 0.369070...` where the off-critical bound of
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555(c)]]
vanishes.

## Standing

**Proved, tier 0.** Consumes
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]]
and
[[theory/g2_divergence/L13602_sharp_repeated_column_and_block_cone_clause/_index|L13602 (tier 0)]].

## Scope

Clause (a) applies to any repeated sub-block (`r >= 5`) inside an
arbitrary cone-clause candidate. Clause (b) covers globally
piecewise-periodic `s`-block candidates with `r_m >= 5`; aperiodic
automatic two-block candidates are handled on
[[theory/g2_divergence/L13606_aperiodic_automatic_two_block_cone_clause/_index|L13606]].

## Evidence

[The evidence script](evidence/main.py) verifies the exact integer
Local Carry-Restart identity and cone preservation on a synthetic
candidate, the `A' = s' = 0` carry-restart thresholds across
`r in {5, 6, 10, 17, 100}`, and exact rational closed-form vs
recursive piecewise-periodic floors for `r_min in {5, 17}` and
`s in {2, 3, 4}`.

## Roadmap

- [ ] Independent adversarial verification under `docs/verification.md` for tier-1 promotion (consuming `L328` and `L13602`).
- [ ] Remove the piecewise-periodic (`r_m >= 5`) block-structure hypothesis toward arbitrary non-periodic cone-clause candidates.
