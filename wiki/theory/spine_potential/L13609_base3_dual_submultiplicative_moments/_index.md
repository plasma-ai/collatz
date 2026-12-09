---
name: theory/spine_potential/L13609_base3_dual_submultiplicative_moments
desc: |
  Exact Base-3 dual submultiplicative moments on Z/3^b Z: general-weight
  submultiplicativity, pair-moment bound dual to L13533 Corollary 3.1,
  exact 3-adic phase transition y_k^* (k >= 2) with zero-float b = 12
  certified separation past infinite-b Base-2 at p = 18/25, y = 8/25,
  exact 3-adic fourth-moment shell decomposition and 3-lift transfer
  identity, and drop-in integration into L13533 Clause (c).
tags: []
sources: []
id: L13609
statement: |
  For integers b >= 1 and g = (g_1, ..., g_b) in Z_(>=1)^b, set
  X_b(g) = sum_(j=1)^b 3^(j-1) 2^(-(g_1 + ... + g_j)) mod 3^b. For a
  summable weight w: Z_(>=1)^b -> R_(>=0), put (G_b[w])(r) =
  sum_(X_b(g) == r mod 3^b) w(g) and B_k[G] = sum_(d mod 3^b)
  (sum_(r mod 3^b) G(r) G(r + d))^k (integer k >= 1). For y in (0, 1)
  and w_y(g) = y^(g_1 + ... + g_b), put G_(b,y) = G_b[w_y],
  B_(k,b)(y) = B_k[G_(b,y)], F_(k,b)^(3)(y) = (log_2 B_(k,b)(y))/(2 k b),
  P_(b,y)(r) = ((1 - y)/y)^b G_(b,y)(r), and T_b^(k)(y) =
  3^(b(k - 1)) B_k[P_(b,y)].
  (a) GENERAL-WEIGHT SUBMULTIPLICATIVITY: for all t, b, k >= 1 and
  summable nonnegative weights w_1 on Z_(>=1)^t, w_2 on Z_(>=1)^b,
  B_k[G_(t+b)[w_1 tensor w_2]] <= B_k[G_t[w_1]] B_k[G_b[w_2]]; hence
  B_(k,t+b)(y) <= B_(k,t)(y) B_(k,b)(y) and
  B_(k,1)(y) = (y^2 / (1 - y^2)^2)^k ((1 + y^2)^k + 2 y^k).
  (b) BASE-3 PAIR-MOMENT BOUND: for any W subset {0, 1}^u (u >= 1) of
  fixed one-count a in {0, ..., u}, p = a/u, and offset-difference
  multiplicity c(x) = #{(w, w') in W^2 : C(w) - C(w') = x}, every
  k, b >= 1 and y in (0, 1) satisfy ||c||_k^k <= y^(-2 k u) B_(k,a)(y)
  (a >= 1) and ||c||_k^(1/2) <= C_(k,b)(y) 2^(u(p F_(k,b)^(3)(y) - log_2 y))
  (0 <= a <= u), with C_(k,b)(y) = (B_(k,1)(y) / B_(k,b)(y)^(1/b))^((b-1)/(2k)) >= 1
  and F_(k,b)^(3)(y) >= log_2 y.
  (c) PHASE TRANSITION AND ZERO-FLOAT b = 12 SEPARATION: (1) For all
  b, k >= 1 and y in (0, 1), F_(k,b)^(3)(y) >= max(log_2(y/(1 - y)) -
  ((k - 1)/(2 k)) alpha, (1/2) log_2(y^2 / (1 - y^2))). For every
  integer k >= 2 (real k > 1), the two branches intersect on (0, 1) at
  y_k^* = (3^(1 - 1/k) - 1) / (3^(1 - 1/k) + 1) (y_2^* = 2 - sqrt(3) =
  0.26794919..., y_3^* = 0.35066702..., both < 1 - theta = 0.36907024...,
  and y_4^* = 0.39015224...; at k = 1, rho_1(y) = (1 - y)/(1 + y) < 1
  on all of (0, 1)), with T_b^(k)(y) >= rho_k(y)^b diverging
  exponentially for y < y_k^* where rho_k(y) = 3^(k - 1) ((1 - y)/(1 + y))^k.
  (2) At b = 12 (3^12 = 531441), y = 8/25, p = 18/25,
  (18/25) F_(2,12)^(3)(8/25) - log_2(8/25) <= 0.604394791105 <
  0.605450810560 <= H_2(18/25) - 1/4 <= inf_(b' >= 1, z > 0)
  [F_(2,b')(z) - (18/25) log_2 z], beating the infinite-b Base-2 lower
  bound by > 0.001056019455 bits per step.
  (d) 3-ADIC SHELL DECOMPOSITION AND 3-LIFT IDENTITY (k = 2): with
  tilde Phi_a(xi) = E[e(xi X_a / 3^a)], tilde Phi_a(3 eta) =
  tilde Phi_(a-1)(eta) (a >= 2), T_a^(2)(y) = sum_(xi mod 3^a)
  |tilde Phi_a(xi)|^4 = 1 + sum_(j=1)^a U_j(y) where U_j(y) =
  sum_(xi in (Z/3^j Z)^x) |tilde Phi_j(xi)|^4, and for a >= 2 every
  eta in (Z/3^(a-1) Z)^x with arbitrary lift tilde eta satisfies
  tilde Phi_a(tilde eta + c 3^(a-1)) = omega^c A(tilde eta) +
  omega^(-c) B(tilde eta) (omega = e^(2 pi i / 3)) and
  U_a(y) = 3 sum_(eta in (Z/3^(a-1) Z)^x) (|A(tilde eta)|^4 +
  4 |A(tilde eta)|^2 |B(tilde eta)|^2 + |B(tilde eta)|^4).
  (e) DROP-IN INTEGRATION INTO L13533 CLAUSE (c): adjoining
  min_(y in Y) [p F_(k,b_3)^(3)(y) - log_2 y] (for any finite menu
  Y subset (0, 1) and b_3 >= 1) inside S_k^dual(p) preserves L13533
  Clause (c) verbatim with R_L^dual(p_0) in place of R_L(p_0).
  [map: occupation exponent dual moments]
status: proved
tier: 0
depends_on: [L13533]
created: 2026-12-07T09:42:30Z
updated: 2026-12-09T08:08:24Z
---

# theory/spine_potential/L13609_base3_dual_submultiplicative_moments

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13609_base3_dual_submultiplicative_moments/_proof|_proof]]: Proof of L13609: finite abelian group cross-moment Cauchy-Schwarz,
3-adic distributional recurrence, general-weight Base-3
submultiplicativity, pair-moment bound, phase transition and
zero-float b = 12 certification, 3-adic shell and 3-lift identities,
and L13533 Clause (c) drop-in integration.

[[theory/spine_potential/L13609_base3_dual_submultiplicative_moments/evidence/_index|evidence/]]: Self-contained exact integer, flint.nmod_poly, 256-bit flint.arb,
and finite FFT verification for L13609: general-weight Base-3
submultiplicativity, exhaustive pair-moment bounds, 3-adic shell and
3-lift identities, and zero-float b = 12 separation past infinite-b
Base-2 at p = 18/25, y = 8/25.

***

**Exact Base-3 dual submultiplicative moments on `Z/3^b Z` (fixed
odd-step count), with a zero-float `b = 12` certification strictly
beating the infinite-`b` Base-2 lower bound `H_2(18/25) - 1/4` by
`> 0.001056` bits per step, exact `3`-adic fourth-moment shell and
`3`-lift identities, and verbatim drop-in integration into `L13533`
Clause (c).**

## Statement

For integers `b >= 1` and `g = (g_1, ..., g_b) in Z_(>=1)^b`, put
`X_b(g) = sum_(j=1)^b 3^(j-1) 2^(-(g_1 + ... + g_j)) mod 3^b`,
`G_b[w](r) = sum_(X_b(g) == r mod 3^b) w(g)`, and
`B_k[G] = sum_(d mod 3^b) (sum_(r mod 3^b) G(r) G(r + d))^k`. For
`y in (0, 1)` and `w_y(g) = y^(g_1 + ... + g_b)`, set
`G_(b,y) = G_b[w_y]`, `B_(k,b)(y) = B_k[G_(b,y)]`,
`F_(k,b)^(3)(y) = (log_2 B_(k,b)(y)) / (2 k b)`,
`P_(b,y)(r) = ((1 - y)/y)^b G_(b,y)(r)`, and
`T_b^(k)(y) = 3^(b(k - 1)) B_k[P_(b,y)]`.

- **(a) General-weight submultiplicativity.** For all `t, b, k >= 1`
  and summable nonnegative weights `w_1, w_2`,
  `B_k[G_(t+b)[w_1 tensor w_2]] <= B_k[G_t[w_1]] B_k[G_b[w_2]]`; hence
  `B_(k,t+b)(y) <= B_(k,t)(y) B_(k,b)(y)` and
  `B_(k,1)(y) = (y^2 / (1 - y^2)^2)^k ((1 + y^2)^k + 2 y^k)`.
- **(b) Base-3 pair-moment bound.** For any `W subset {0, 1}^u` of
  fixed one-count `a` (`p = a/u`) and offset-difference count `c(x)`
  (with `C(w)` as in
  [[theory/spine_potential/L13531_two_parity_windows_half_floor/_index|L13531]]),
  `||c||_k^k <= y^(-2 k u) B_(k,a)(y)` (`a >= 1`) and
  `||c||_k^(1/2) <= C_(k,b)(y) 2^(u(p F_(k,b)^(3)(y) - log_2 y))`
  (`0 <= a <= u`), with `C_(k,b)(y) >= 1` and `F_(k,b)^(3)(y) >= log_2 y`.
- **(c) Phase transition and zero-float `b = 12` separation.**
  1. `F_(k,b)^(3)(y) >= max(log_2(y/(1 - y)) - ((k - 1)/(2 k)) alpha, (1/2) log_2(y^2/(1 - y^2)))`.
     For every `k >= 2` (real `k > 1`), the two branches meet on
     `(0, 1)` at `y_k^* = (3^(1 - 1/k) - 1) / (3^(1 - 1/k) + 1)`
     (`y_2^* = 2 - sqrt(3) = 0.26794919...`,
     `y_3^* = 0.35066702...`, both `< 1 - theta = 0.36907024...`, and
     `y_4^* = 0.39015224...`; at `k = 1`, `rho_1(y) = (1 - y)/(1 + y) < 1`
     on all of `(0, 1)`), with `T_b^(k)(y) >= rho_k(y)^b` diverging
     exponentially for `y < y_k^*`.
  2. At `b = 12` (`3^12 = 531,441`), `y = 8/25`, and `p = 18/25`,
     `(18/25) F_(2,12)^(3)(8/25) - log_2(8/25) <= 0.604394791105 < 0.605450810560 <= H_2(18/25) - 1/4 <= inf_(b' >= 1, z > 0) [F_(2,b')(z) - (18/25) log_2 z]`,
     strictly beating the infinite-`b` Base-2 lower bound by
     `> 0.001056019455` bits per step.
- **(d) Exact `3`-adic fourth-moment shell decomposition and `3`-lift
  identity (`k = 2`).** `tilde Phi_a(3 eta) = tilde Phi_(a-1)(eta)`,
  `T_a^(2)(y) = 1 + sum_(j=1)^a U_j(y)`, and for `a >= 2`,
  `U_a(y) = 3 sum_(eta in (Z/3^(a-1) Z)^x) (|A(tilde eta)|^4 + 4 |A(tilde eta)|^2 |B(tilde eta)|^2 + |B(tilde eta)|^4)`.
- **(e) Drop-in integration into `L13533` Clause (c).** Adjoining
  `min_(y in Y) [p F_(k,b_3)^(3)(y) - log_2 y]` into `S_k^dual(p)`
  preserves
  [[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]]
  Clause (c) verbatim with `R_L^dual(p_0)` in place of `R_L(p_0)`.

The complete proof is on [the proof page](_proof.md).

## What it says

On
[[theory/spine_potential/L13608_global_l13533_base2_moment_ceiling/_index|L13608]],
`L13533`'s Base-2 moment scheme is capped globally at `eta <= 0.0771`
because at high odd-step density `p > theta` the offset `C(w)` has
bit-width `alpha p u > u`, whereas reduction mod `2^u` captures at most
`u` bits of dispersion. Dualizing from `Z/2^b Z` (fixed step count) to
`Z/3^b Z` (fixed odd-step count) recovers all `alpha p u` bits of
dispersion while preserving exact submultiplicativity (clause (a)),
the pair-moment bound (clause (b)), and verbatim compatibility with
`L13533` Clause (c) (clause (e)). Already at `b = 12`, clause (c.2)
beats the infinite-`b` Base-2 lower bound at `p = 18/25` without
floating-point arithmetic; proving subexponential shell growth
`T_b^(k)(y) = 2^(o(b))` on `(y_k^*, 1)` for `k in {2, 3}` via clause
(d) is the remaining analytic step to surpass `L13608`'s `0.0771`
global Base-2 ceiling within the `L13607` `0.095318...` barrier.

## Standing

**Proved, tier 0.** Clauses (a)–(d) are self-contained (`L13531`
defines `C(w)`); clause (e) consumes
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533 (tier 0)]].

## Scope

Clause (c.2) establishes strict finite-`b` separation at `p = 18/25`
(`0.72`). Proving `T_b^(k)(y) = 2^(o(b))` on `(y_k^*, 1)` (the analytic
condition needed to lower `L R_L^dual(theta)` past `L13608`'s `0.9229`
ceiling across the full profile) remains open; naive 1-step Minkowski
(factor `>= 9/8`) and `L^inf`–`L^2` splitting on clause (d) do not
suffice.

## Evidence

[The evidence script](evidence/main.py) verifies general non-exponential
weight submultiplicativity, the closed form `B_(k,1)(y)`, exhaustive
gap-encoding and pair-moment bounds (`u in {4, 6, 8}`, all `a = 0..u`),
shell telescoping and the `3`-lift identity (`a <= 7 / 6`), and executes
the full zero-float `b = 12` exact integer recursion + `flint.nmod_poly`
autocorrelation modulo `2^61 - 1` + 256-bit `flint.arb` separation
certification with zero external files.

## Roadmap

- [ ] Independent adversarial verification under `docs/verification.md` for tier-1 promotion (consuming `L13533` in Clause (e)).
- [ ] Prove subexponential shell growth `T_b^(k)(y) = 2^(o(b))` on `(y_k^*, 1)` for `k in {2, 3}` to surpass [[theory/spine_potential/L13608_global_l13533_base2_moment_ceiling/_index|L13608]]'s global Base-2 ceiling across the full profile.
