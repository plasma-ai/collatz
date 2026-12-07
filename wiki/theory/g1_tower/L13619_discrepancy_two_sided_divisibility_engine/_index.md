---
name: theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine
desc: |
  Hoeffding-sharpened discrepancy-adaptive two-sided divisibility engine
  for depth-d Collatz plateau hops, extracting both 3^(d r) and
  2^(a r + phi_r) from shifted past/future integer forms. Yields the
  universal d^2 entry-height bound, clearance inequality up to
  (2.02 alpha)^2 (d/log_2 d)^2 hops, doubling-schedule threshold
  3 alpha^2 / 4, verified d = 12 witness, and theta-Holder Omega(d^((1+theta)/theta)) scaling.
tags: []
sources: []
id: L13619
statement: |
  Let T(x) = x/2 for even x and T(x) = (3x + 1)/2 for odd x on Z_(>=1),
  and put alpha = log_2 3. Fix an integer depth d >= 6, and set
  a = floor(alpha d) - 2 >= 7, p = 2^a, R = 3^d, u = R - 2^d, and
  v = u/R in (0, 1). Suppose positive integers X_0, ..., X_k (k >= 1)
  satisfy the depth-d hop recurrence p 2^(b_i) X_(i+1) = R X_i + u
  (0 <= i < k) along a binary word b = b_0 ... b_(k-1) in {0, 1}^k. Put
  lambda_i = alpha d - a - b_i in (1, 3) and Lambda = sum_(i=0)^(k-1) lambda_i.
  For integers 1 <= r <= k/2 and r <= t <= k - r, define
  P_(t,j) = sum_(i=t-j)^(t-1) b_i (1 <= j <= r) and
  F_(t,j) = sum_(i=t)^(t+j-1) b_i (0 <= j <= r, F_(t,0) = 0).
  (a) DISCREPANCY-ADAPTIVE TWO-SIDED DIVISIBILITY ENGINE: let s >= 1 be
  an integer and T subset {r, ..., k - r} be nonempty such that for some
  integers pi_j, phi_j and nonnegative integers delta_j^-, delta_j^+,
  pi_j <= P_(t,j) <= pi_j + delta_j^- (1 <= j <= r) and
  phi_j <= F_(t,j) <= phi_j + delta_j^+ (0 <= j < r) for all t in T. Put
  Sigma_delta = sum_(j=1)^r delta_j^- + sum_(j=0)^(r-1) delta_j^+. Let
  T_sp = {t_1 < ... < t_n} subset T have size n >= 1 with
  sum_(i=t_nu)^(t_(nu+1)-1) lambda_i >= s (1 <= nu < n) (greedy
  Lambda-spacing always yields n(s + 3) > sum_(t in T) lambda_t), and
  set phi_r = min_(t in T_sp) F_(t,r) >= 0. If either
  (i) n s > Sigma_delta + 2 r (s + log_2 n), or
  (ii) n s > Sigma_delta + 2 r s + r log_2 n + r log_2(4 ln(8 r)) + 1,
  then log_2(X_0 + 2) + Lambda > (a + alpha d) r + phi_r - s.
  (b) UNIVERSAL d^2 BOUND, DOUBLING SCHEDULE, AND d = 12 WITNESS: there
  is an absolute constant c > 0 such that for all d >= 6, k >= 1, and
  b in {0, 1}^k, log_2(X_0 + 1) + Lambda >= (1 - c k^(-1/8))(a + alpha d) sqrt(Lambda).
  Consequently: (i) for every fixed A < (2.02 alpha)^2 = 10.25039784...,
  there is d_0(A) such that every depth-d chain obeying the recurrence
  with depth(X_k) = d satisfies k log_2(1 + q) <= 1.01 log_2(X_0 + 1)
  (C = 0) whenever d >= d_0(A) and 1 <= k <= A (d / log_2 d)^2; (ii) for
  doubling depths d_n = 64 * 2^n (n >= 0) with arbitrary plateau lengths
  L_n >= 1 and arbitrary bits b_(n,i), every positive integer follower
  obeys limsup L_n / d_n^2 >= 3 alpha^2 / 4 = 1.88407959...; and (iii)
  at d = 12 (a = 17, 20-bit word 01101001100101101001, N = 350), the
  350-bit least bank yields Z = X_2 - X_4 - X_5 + X_6 > 0 (370 bits)
  with v_2(Z) = 34 = 2a, v_3(Z) = 24 = 2d, all four shifted-row
  equations vanishing, and all 21 anchors present-dominated on the entire
  future.
  (c) THETA-HOLDER DISCREPANCY SCALING: fix delta in (0, 1], C > 0, and
  theta in [0, 1). If b in {0, 1}^k admits a slope rho in [0, 1] and
  T subset {r, ..., k - r} of size |T| >= delta(k - 2r + 1) with
  |P_(t,j) - rho j| <= C j^theta (1 <= j <= r) and
  |F_(t,j) - rho j| <= C j^theta (0 <= j < r) for all t in T, then for
  theta in (0, 1) and k >= k_0(delta, C, theta),
  log_2(X_0 + 1) + Lambda >= c_1(delta, C, theta) d k^(1/(1 + theta)) - O(k^(1/(1 + theta))),
  raising the entry-height floor to Omega(d^((1 + theta)/theta)) bits
  (and for theta = 0, giving linear-in-k growth whenever log_2 k = o(d)).
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T10:43:42Z
---

# theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/_proof|_proof]]: Proof of L13619: greedy Lambda-spacing, shifted past/future integer
linear forms, elementary pigeonhole and Hoeffding-sharpened kernel
existence, nonvanishing two-sided divisibility by 2^(a r + phi_r) 3^(d r),
universal d^2 and doubling-schedule deductions, exact d = 12 audit, and
theta-Holder scaling.

[[theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/evidence/_index|evidence/]]: Certified 133-bit flint.arb and exact integer verification for L13619:
Hoeffding box-count margin > 1, Corollary 1.1 constants (2.02 alpha)^2
and 3 alpha^2 / 4, and complete exact audit of the d = 12, 20-bit
witness through t = 796.

***

**A discrepancy-adaptive, Hoeffding-sharpened two-sided divisibility
engine for depth-`d` Collatz plateaus that extracts simultaneous
divisibility by `2^(a r + phi_r) 3^(d r)`, formalizes the universal
`d^2` clearance and doubling-schedule bounds, and lifts the entry-height
ceiling to `Omega(d^((1 + theta)/theta))` under `theta`-Holder local
discrepancy.**

## Statement

Fix depth `d >= 6`, `a = floor(alpha d) - 2`, `p = 2^a`, `R = 3^d`,
`u = R - 2^d`, and positive integers `X_0, ..., X_k` obeying
`p 2^(b_i) X_(i+1) = R X_i + u` along `b in {0, 1}^k`, with
`lambda_i = alpha d - a - b_i in (1, 3)` and
`Lambda = sum_(i=0)^(k-1) lambda_i`. Put
`P_(t,j) = sum_(i=t-j)^(t-1) b_i` and `F_(t,j) = sum_(i=t)^(t+j-1) b_i`.

- **(a) Discrepancy-adaptive two-sided divisibility engine.** Let
  `1 <= r <= k/2`, `s >= 1`, and `T subset {r, ..., k - r}` satisfy
  `pi_j <= P_(t,j) <= pi_j + delta_j^-` (`1 <= j <= r`) and
  `phi_j <= F_(t,j) <= phi_j + delta_j^+` (`0 <= j < r`) for all
  `t in T`, with `Sigma_delta = sum delta_j^- + sum delta_j^+`. For any
  `T_sp = {t_1 < ... < t_n} subset T` with consecutive `lambda`-sums
  `>= s` (greedy spacing guarantees `n(s + 3) > sum_(t in T) lambda_t`)
  and `phi_r = min_(t in T_sp) F_(t,r)`, if either
  `n s > Sigma_delta + 2 r (s + log_2 n)` or the Hoeffding-sharpened
  condition `n s > Sigma_delta + 2 r s + r log_2 n + r log_2(4 ln(8 r)) + 1`
  holds, then `log_2(X_0 + 2) + Lambda > (a + alpha d) r + phi_r - s`.
- **(b) Universal `d^2` bound, doubling schedule, and `d = 12` witness.**
  For an absolute `c > 0`, every `d >= 6`, `k >= 1`, and `b in {0, 1}^k`
  satisfies `log_2(X_0 + 1) + Lambda >= (1 - c k^(-1/8))(a + alpha d) sqrt(Lambda)`.
  This yields the clearance inequality (`C = 0`) for
  `1 <= k <= A (d / log_2 d)^2` (`A < (2.02 alpha)^2 = 10.25039784...`,
  `d >= d_0(A)`), the doubling-schedule threshold
  `limsup L_n / d_n^2 >= 3 alpha^2 / 4 = 1.88407959...` for
  `d_n = 64 * 2^n`, and exact verification of the `d = 12` (`a = 17`,
  `N = 350`) witness (`350`-bit least bank, `Z = X_2 - X_4 - X_5 + X_6`
  of `370` bits with `v_2(Z) = 34`, `v_3(Z) = 24`, all `21` anchors pd
  on the entire future).
- **(c) `theta`-Holder discrepancy scaling.** Whenever `T subset {r, ..., k - r}`
  of size `>= delta(k - 2r + 1)` obeys `|P_(t,j) - rho j| <= C j^theta`
  and `|F_(t,j) - rho j| <= C j^theta` for some `rho in [0, 1]` and
  `theta in (0, 1)`, one obtains
  `log_2(X_0 + 1) + Lambda >= c_1(delta, C, theta) d k^(1/(1 + theta)) - O(k^(1/(1 + theta)))`,
  yielding an `Omega(d^((1 + theta)/theta))`-bit entry-height floor
  (and linear-in-`k` growth at `theta = 0` when `log_2 k = o(d)`).

The complete proof is on [the proof page](_proof.md).

## What it says

Normalizing the `2r` past and future bit-sum rows by their local minima
and maxima `(pi_j, phi_j, delta_j^-, delta_j^+)` over an arbitrary good
subset `T` turns the two-sided divisibility mechanism of
[[research/spine_potential/g1_tower_kill_l527/routes/clearance_inequality/_index|the clearance-inequality First Report]]
into a discrepancy-adaptive engine. Replacing naive box pigeonhole by a
Hoeffding concentration step cuts the `2 r log_2 n` row-sum entropy
overhead in half to `r log_2 n + r log_2(4 ln(8 r)) + 1` while keeping
the extra future dyadic factor `2^(phi_r)`. Clause (b) places the full
First Report (`d^2` plateau bound, clearance range, doubling schedule,
and `d = 12` witness) on a self-contained tier-0 card, and clause (c)
shows that sublinear `theta`-Holder local discrepancy directly breaks
past the `O(d^2)` ceiling to `Omega(d^((1 + theta)/theta))` bits.

## What it does not give

- **No worst-case breach of `O(d^2)` for arbitrary words.** On an
  unrestricted word `b in {0, 1}^k`, `Sigma_delta = r^2` still caps
  `r < sqrt(Lambda)` and entry height at `O(d^2)`. For almost-all-word
  `Omega(d^3)` bounds and logarithmic-depth partial-tube exclusions, see
  [[theory/g1_tower/L13620_cubic_plateau_entry_and_doubling/_index|L13620]]
  and
  [[theory/g1_tower/L13621_log_depth_partial_tube_exclusion/_index|L13621]].
- **One depth per plateau.** The recurrence (1.1) requires constant
  depth `d` across the `k` hops.

## What was on file and what is new

[[theory/g1_tower/L13513_fixed_depth_hop_bounds/_index|L13513 (a)]] and
[[theory/g1_tower/L13514_finite_entry_price_and_box_capacity/_index|L13514 (a)]]
proved `O(d^2)`-bit bounds for general words of one depth, while
[[research/spine_potential/g1_tower_kill_l527/routes/clearance_inequality/_index|clearance_inequality First Report]]
held the unfiled two-sided divisibility argument giving
`3 alpha^2 / 4` and `(2.02 alpha)^2 (d / log_2 d)^2`. This card
formalizes that report with zero imports and adds shifted-row
discrepancy adaptivity, Hoeffding's factor-of-2 reduction on the
`r log_2 n` overhead, the extra `2^(phi_r)` divisor, and `theta`-Holder
`Omega(d^((1 + theta)/theta))` scaling.

## Standing

Proved, tier 0: author-recorded by Plasma AI. Zero corpus dependencies;
every inequality and finite witness is self-contained. No independent
review is filed under the verification contract, and no Lean declaration
covers the claim.

**Area frame.**
[[theory/g1_tower/_index|The g1_tower chapter frames plateau entry-height bounds, doubling schedules, and clearance inequalities]].

**Comparison-only references.**
[[theory/g1_tower/L13513_fixed_depth_hop_bounds/_index|L13513]],
[[theory/g1_tower/L13514_finite_entry_price_and_box_capacity/_index|L13514]],
[[theory/g1_tower/L13620_cubic_plateau_entry_and_doubling/_index|L13620]],
[[theory/g1_tower/L13621_log_depth_partial_tube_exclusion/_index|L13621]],
and
[[research/spine_potential/g1_tower_kill_l527/routes/clearance_inequality/_index|clearance_inequality]]
are cited for context only; no proof step consumes them.

## How to verify

Read [the proof page](_proof.md), then run the verification driver from
the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/evidence/main.py
```

Both default and `--quick` runs complete in under one second and verify
the Hoeffding margin `> 1`, the `(2.02 alpha)^2` and `3 alpha^2 / 4`
enclosures in 133-bit `flint.arb`, and the complete exact `d = 12`
witness including forward pd certification through `t = 796`.

## Roadmap

- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] Extend two-sided divisibility across varying-depth hops or
      multiple simultaneous discrepancy tubes
