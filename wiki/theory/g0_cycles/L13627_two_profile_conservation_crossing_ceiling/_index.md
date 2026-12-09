---
name: theory/g0_cycles/L13627_two_profile_conservation_crossing_ceiling
desc: |
  Two-profile 3-adic conservation fast-crossing ceiling at B = 7/4 giving A in
  (9.65524, 9.65525), C = A ln(7/4) in (5.40322, 5.40323) (>9x below L13550),
  threshold T(delta) = (4000/delta)(1 + ln(1/delta)), exact s = 2 bound at B_2
  = 9/4 forcing ln K < m ln(log_2 3) for ln m >= 45, cycle circuit floor m >
  (ln K)(ln ln K)/(C + delta), and universal orbit even-step floor liminf E_t
  / (ln t ln ln t) >= 1/C > 0.18507. Proved from L328 and Evertse-Ferretti
  (2013) Thm 3.1.
tags: []
sources:
  - Evertse and Ferretti, A further improvement of the Quantitative Subspace
    Theorem, Annals of Mathematics 177 (2013), 513-590, Theorem 3.1
    (library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1).
id: L13627
statement: |
  For the shortcut map T(x) = x/2 (x even), (3x + 1)/2 (x odd) on the
  positive integers, a maximal odd run is a maximal block of consecutive
  odd terms of an orbit, a circuit is such a run together with the even
  terms that follow it, theta = log_2 3, b = theta - 1 = log_2(3/2),
  h(x) = log_2(x + 1), and ln is the natural logarithm. Put B = 7/4,
  b_e = 5855/10000, D_U = 3/(4b) - 1/120000, c_U = 1/D_U,
  sigma_U = 3/(4b) - 1 - (1 + 2b)/120000, L_(H,lo) = sigma_U - 10^(-6),
  L_(H,hi) = (1 + b_e) + (1 + (1 + b_e + b)/120000 + 10^(-6)) c_U,
  eta_sav = (1 - (1 + b/120000) c_U) / L_(H,hi), eps = 37/10000,
  err_om = theta / (40000 L_(H,lo)),
  delta_grid = eta_sav - eps - err_om - 4/20000,
  R_sum = 2 + 10^(-6)/L_(H,lo) + err_om + 1/40000,
  rho = R_sum / delta_grid,
  A = 2 ((rho + 1) ln(rho + 1) - rho ln rho) + ln 4,
  C = A ln(7/4), and T(delta) = (4000/delta)(1 + ln(1/delta)) for
  0 < delta <= 1; then 9.65524 < A < 9.65525 and 5.40322 < C < 5.40323.
  Let z_0, z_1, ..., z_M (M >= 0) be the starts of M + 1 consecutive
  maximal odd runs of the T-orbit of a positive integer, with
  h_i = h(z_i). For each real B_0 > 1 and integer j >= 0 such that some
  i <= M has h_i >= B_0^j h_0, let t_j^(B_0) be the least such i.
  (a) FAST-CROSSING COUNTS:
  (a1) For B_0 = 7/4 and every integer r >= 2,
  #{j >= 0 : t_(j+1)^(7/4) is defined and t_(j+1)^(7/4) - t_j^(7/4) <= r}
  < (r + 1)^20 e^(A r + 98).
  (a2) For B_0 = 9/4 and r = 1 (without using the 1 <= x <= 1024 check),
  #{j >= 0 : t_(j+1)^(9/4) is defined and t_(j+1)^(9/4) - t_j^(9/4) <= 1}
  <= F_(9/4)(1) = 7 + 242 * 10^9 * 2^21 * ln(18) * ln(2 ln 9)
  < 2.18 * 10^18.
  (b) SEGMENT HEIGHT GROWTH: for every M >= 1 and 0 < delta <= 1 with
  ln M >= T(delta), ln(max_(0 <= i <= M) h_i / h_0) < (C + delta) M / ln M.
  (c) CYCLES: every positive T-cycle with K >= 2 odd elements and m
  circuits in one least period satisfies:
  (c1) ln K < (C + delta) m / ln m whenever 0 < delta <= 1 and
  ln m >= T(delta);
  (c2) ln K < m ln(log_2 3) whenever ln m >= 45;
  (c3) m > (ln K)(ln ln K)/(C + delta) whenever 0 < delta <= 1 and
  ln ln K >= T(delta) + 2.
  (d) UNIVERSAL ORBIT EVEN-STEP FLOOR: on the T-orbit of every positive
  integer n >= 1, letting E_t be the number of even terms among
  n, T(n), ..., T^(t-1)(n),
  liminf_(t -> infinity) E_t / (ln t ln ln t) >= 1/C > 0.18507.
  The proof uses Evertse and Ferretti (2013), Theorem 3.1, and L328 (for
  clause (c)). [map: shortcut T]
status: proved
tier: 0
depends_on: [L328]
created: 2026-12-07T10:45:41Z
updated: 2026-12-09T07:07:00Z
---

# theory/g0_cycles/L13627_two_profile_conservation_crossing_ceiling

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13627_two_profile_conservation_crossing_ceiling/_proof|_proof]]: Self-contained proof of L13627: orbit identities (F1)-(F4), (F6), (F7);
anchored crossings at B = 7/4; x >= 1025 floor and height-canceling L_H
bound; 3-adic conservation and two-profile discretization via
Evertse-Ferretti Theorem 3.1; reverse-diagonal 2-adic determinant lemma;
exact s = 2 bound at B_2 = 9/4 (q = 1, 242 types); deductions of (b),
(c1)-(c3), and (d); and check of Theorem 3.1 hypotheses (3.1)-(3.10)
and its L^infinity norm convention.

[[theory/g0_cycles/L13627_two_profile_conservation_crossing_ceiling/evidence/_index|evidence/]]: Exact integer, Fraction, and 256-bit flint.arb verification suite for
L13627: 1 <= x <= 1024 peak check, closed-form constant enclosures
(B = 7/4 and Remark b_e = 1), direct F(r) bounds through r = 500,
(T1)-(T2) and L328 auxiliary bounds, crossing-vector and two-profile
telescoping checks on 15 real orbit windows, separated-scale exact
integer reverse-diagonal 2-adic determinants (s = 2, 3, 4) with
singular control, and exact s = 2 certification of F_(9/4)(1) and
psi(45) > 0 > psi(44).

***

**Two-profile 3-adic conservation cuts the subexponential odd-step
ceiling constant from `48.96` (`L13550`) to `C < 5.41`, lowers the
cycle sub-exponential dominance threshold from `ln m >= 159` to
`ln m >= 45` (more than `3.2 * 10^49` lower in `m`), and raises the
universal orbit even-step floor above `0.18507 ln t ln ln t`.**

## Statement

Use the shortcut map `T(x) = x/2` for even `x` and `T(x) = (3x + 1)/2`
for odd `x`, on the positive integers. Write `theta = log_2 3 = 1.58496250...`,
`b = theta - 1 = log_2(3/2) = 0.58496250...`, `lambda_0 = ln theta = 0.46056074...`,
`h(x) = log_2(x + 1)`, and `ln` for the natural logarithm. A
**maximal odd run** of a `T`-orbit is a maximal block of consecutive
odd terms; a **circuit** is such a run followed by the even terms
immediately after it.

Put `B = 7/4`, `b_e = 5855/10000`, and define the explicit positive reals

    D_U = 3/(4b) - 1/120000,                   c_U = 1 / D_U,
    sigma_U = 3/(4b) - 1 - (1 + 2b)/120000,    L_(H,lo) = sigma_U - 10^(-6),
    L_(H,hi) = (1 + b_e) + (1 + (1 + b_e + b)/120000 + 10^(-6)) c_U,
    eta_sav = (1 - (1 + b/120000) c_U) / L_(H,hi),
    eps = 37/10000,                            err_om = theta / (40000 L_(H,lo)),
    delta_grid = eta_sav - eps - err_om - 4/20000,
    R_sum = 2 + 10^(-6)/L_(H,lo) + err_om + 1/40000,
    rho = R_sum / delta_grid,
    A = 2 ((rho + 1) ln(rho + 1) - rho ln rho) + ln 4,
    C = A ln(7/4),                             T(delta) = (4000/delta)(1 + ln(1/delta))

for `0 < delta <= 1`. Certified 256-bit ball enclosures give
`9.65524 < A < 9.65525` and `5.40322 < C < 5.40323`.

Let `z_0, z_1, ..., z_M` (`M >= 0`) be the starts of `M + 1` consecutive
maximal odd runs of the `T`-orbit of a positive integer, in order, with
`h_i = h(z_i)`. For each real `B_0 > 1` and integer `j >= 0` such that
some `i <= M` has `h_i >= B_0^j h_0`, let `t_j^(B_0)` be the least such `i`.

- **(a) Fast-crossing counts.**
  - **(a1)** For `B_0 = 7/4` and every integer `r >= 2`,
    `#{j >= 0 : t_(j+1)^(7/4) is defined and t_(j+1)^(7/4) - t_j^(7/4) <= r} < (r + 1)^20 e^(A r + 98)`.
  - **(a2)** For `B_0 = 9/4` and `r = 1` (requiring no finite verification
    of `1 <= x <= 1024`),
    `#{j >= 0 : t_(j+1)^(9/4) is defined and t_(j+1)^(9/4) - t_j^(9/4) <= 1} <= F_(9/4)(1) = 7 + 242 * 10^9 * 2^21 * ln(18) * ln(2 ln 9) < 2.18 * 10^18`.
- **(b) Segment height growth.** For every `M >= 1` and `0 < delta <= 1`
  with `ln M >= T(delta)`,
  `ln(max_(0 <= i <= M) h_i / h_0) < (C + delta) M / ln M`.
- **(c) Cycles.** Every positive `T`-cycle with `K >= 2` odd elements
  and `m` circuits in one least period satisfies:
  - **(c1)** `ln K < (C + delta) m / ln m` whenever `0 < delta <= 1` and
    `ln m >= T(delta)`;
  - **(c2)** `ln K < m ln(log_2 3)` whenever `ln m >= 45`;
  - **(c3)** `m > (ln K)(ln ln K)/(C + delta)` whenever `0 < delta <= 1`
    and `ln ln K >= T(delta) + 2`.
- **(d) Universal orbit even-step floor.** On the `T`-orbit of every
  positive integer `n >= 1`, letting `E_t` be the number of even terms
  among `n, T(n), ..., T^(t-1)(n)`,
  `liminf_(t -> infinity) E_t / (ln t ln ln t) >= 1/C > 0.18507`.

*(Remark: without the finite verification on `1 <= x <= 1024`, replacing
`b_e` by `1` via the trivial odd-step bound `(3x + 1)/2 <= 2x` still
gives `C < 5.59` with the same `T(delta)`, adjusting only two internal
auxiliary bounds in the proof: `4.14 -> 4.87` in `q(r)` and `12 -> 13`
in `(T1)`.)*

The complete self-contained proof is on [the proof page](_proof.md).

## What it says

Four structural improvements replace the coarse three-place variation
grid of
[[theory/g0_cycles/L13550_deepest_half_crossing_ceiling/_index|L13550]]
(`A = 17.6567...`, `C = 48.9549...`, `T(delta) = (30000/delta)(1 + ln(1/delta))`,
`ln m >= 159`):

1. **Shifted anchoring at `B = 7/4`.** Starting each crossing at
   `i_0 = max(0, t_j - 1)` enforces `h_(i_0) <= U` instead of
   `h_(t_j) < 2U`, keeping the relative saving `D - h_f > 0.282 U`
   positive even at the small ratio `B = 7/4` (shrinking `ln B` from
   `ln 16 = 2.7725...` to `ln(7/4) = 0.5596...`).
2. **`h_(s-1)`-canceling height bound.** Counting total odd and even
   steps between the first and last retained starts cancels
   `log_2 z_tilde_(s-1)` identically inside `log_2 Z_* = N + log_2 a_(s-1)`,
   dropping the ratio `L_H / D` from `6` to `L_(H,hi) < 2.366` (using
   the exact deterministic `x >= 1025` floor from `1 <= x <= 1024`, peak
   `125252 < 2^17`).
3. **Exact 3-adic conservation law and toll elimination.** Factoring
   `g = gcd(Z_0, ..., Z_(s-1)) = 3^mu g'` forces simultaneously
   `Y_0 <= 1 + mu_1` (via `g' | a_0`) and
   `x_(s-2) <= 1 - mu_1 + log_2(s)/L_H + delta_om` (via `3^mu | B_(s-2)`),
   eliminating `mu_1` from the combined range `R_2 + R_3 <= R_sum` while
   `(F6)` eliminates the archimedean toll `log_2 B_(k-1)` in terms of
   the two monotone profiles `(x_k)` and `(Y_k)`. Replacing the
   three-profile variation count `P(s)^3 ~ (30004 e)^(3s)` by two
   monotone grids `binom(floor(rho s) + s, s)^2` cuts `C` by a factor
   of `9.06` (and by `198` relative to
   [[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501]]'s
   `1070`, raising the universal even-step floor `1/C > 0.18507` by over
   `98x` relative to `L13501`'s `1/530 = 0.00188679...`).
4. **Exact `s = 2`, `q = 1` bound at `B_2 = 9/4`.** Since `9/4 > log_2 3`,
   every `1`-circuit crossing at `B_2 = 9/4` has `j >= 1` and exactly
   `s = 2` circuits with zero omitted runs, exact saving `> 0.71729`,
   only `242` fixed types, and scale separation `q = 1` (consecutive
   eligible crossings are already linearly independent in `Q^2`). This
   certifies `F_(9/4)(1) < 2.18 * 10^18` and lowers the cycle ceiling
   `ln K < m ln(log_2 3)` from `ln m >= 159` to `ln m >= 45`
   (`e^114 > 3.2 * 10^49` lower in `m`).

## What it does not give

- **No change in asymptotic order.** Like `L13501` and `L13550`, the
  fast-crossing count remains single-exponential in `r`, so the cycle
  ceiling remains of order `m / ln m` and the universal even-step floor
  remains of order `ln t ln ln t`. See
  [[research/g0_cycles/fast_crossing_count_l13500/_index|the fast-crossing research note]]
  for the obstruction to subexponential `e^(o(r))` counts.
- **No cycle exclusions in computationally reachable ranges.** Clause
  `(c2)` takes effect at `ln m >= 45` (`m > 3.4 * 10^19`), and Clause
  `(c1)` takes effect at `ln m >= 4000`.
- **Inherits published theorem dependencies.** Clauses `(a)`, `(b)`, and
  `(d)` use Theorem 3.1 of Evertse and Ferretti (2013) as published;
  Clause `(c)` also uses `L328`.

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review is
filed under the verification contract, and no Lean declaration covers the
claim. Every elementary orbit lemma, the reverse-diagonal 2-adic
determinant lemma, and the `L328` cycle reductions are proved inline on
[the proof page](_proof.md), so the proof has zero load-bearing
dependence on tier-0 `L13550` or `L13501`.

**Dependency roles.**

- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]]
  supplies `|log_2 3 - n/K| > 1/(360 K^(143/10))` for Clause `(c)` only
  (giving `h_0 < 22 log_2 K` for `K >= 2`). Clauses `(a)`, `(b)`, and
  `(d)` do not use `L328`.
- [[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|Evertse and Ferretti (2013), Theorem 3.1]]
  (held in the library at read status *claims checked; proof not
  verified*, with height conventions on
  [[../library/evertse_ferretti_2013_quantitative_subspace/definitions|its definitions page]])
  supplies the subspace count
  `N_EF(s, eps) = 10^9 * 4^s * s^14 * eps^(-3) * ln(3 eps^(-1) (s + 1)) * ln(eps^(-1) ln(3 (s + 1)))`
  over `Q` at `S = {infinity, 2, 3}` under the theorem's `L^infinity`
  sup-norm convention (`||x||_v = max_j |x_j|_v`, projective sup-norm
  height `H(x) = ||x||_infinity / gcd(x)`, inhomogeneous sup-norm
  coefficient height `H*(L) = H(1, alpha_1, ..., alpha_s)`) in Section 3
  (`s >= 2`, `eps = 37/10000`) and Section 4 (`s = 2`, `eps_2 = 1/2`).
  Section 6 of [the proof page](_proof.md) states `N_EF(s, eps)`, checks
  every hypothesis `(3.1)-(3.10)`, and verifies the `L^infinity` norm
  convention explicitly.

## How to verify

Read [the proof page](_proof.md), then run the executable suite from the
repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L13627_two_profile_conservation_crossing_ceiling/evidence/main.py
```

Both full and `--quick` runs complete in under one second under
`python -O` and check all constants (at `b_e = 5855/10000` and Remark
`b_e = 1`), the exhaustive `1 <= x <= 1024` check, `F(r)` through
`r = 500` (`r = 100` in `--quick`), `(T1)`-`(T2)` and `L328` constants,
all crossing-vector and two-profile telescoping inequalities on 15 real
orbit windows, separated-scale exact integer reverse-diagonal 2-adic
determinants (`s = 2, 3, 4`) with singular negative control, and the
exact `s = 2` certification of `F_(9/4)(1)` and `psi(45) > 0 > psi(44)`.

## Roadmap

- [ ] Independent fresh-context adversarial verification of `L13627`
      (tier 1; all dependencies are already tier 1 or library cards).
- [ ] Subexponential fast-crossing count `F(r) <= e^(o(r))`, which would
      lower the asymptotic order below `m / ln m`.
