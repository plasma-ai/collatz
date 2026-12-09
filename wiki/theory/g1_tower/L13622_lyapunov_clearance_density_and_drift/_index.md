---
name: theory/g1_tower/L13622_lyapunov_clearance_density_and_drift
desc: |
  Certified 81-entry integer Lyapunov vector proving W_t(z) <=
  3000 (3001/1000)^t (eta_81 = 0.08122334... > 812/10000), slashing
  clearance-inequality thin-set exponent to 9764/10000 < 42/43 and
  uniform chain-density error to 9769/10000 < 43/44 (> 2.24x power
  saving), plus self-contained finite-segment occupation A(U) <= 12
  U^(H_2(p_0)) <= 12 U^(19/20), single-orbit drift 0 < J <= K_0(1+q)2^(-q/3),
  and complete audit of p_64, [601, 33, 1], (p=3, r=2, a=535), and B_(2,7), B_(3,7).
tags: []
sources: []
id: L13622
statement: |
  Let T(x) = x/2 for even x and T(x) = (3x + 1)/2 for odd x on Z_(>=1),
  and put alpha = log_2 3, p_0 = 1/alpha = log_3 2, a_t = v_2(x_t + 1),
  and B_t = 3 a_t - 2 t. A present-dominated (pd) anchor is a maximal-odd-run
  start c (a_c >= 1, with c = 0 or a_(c-1) = 0) satisfying
  B_c = max_(s >= c) B_s, with depth d = a_c and even exit e = c + d. A chain
  c_0 < c_1 < ... < c_k (k >= 1) consists of successive pd anchors on an orbit
  (from an odd start x = x_0, c_0 = 0 has B_0 = max_(s >= 0) B_s, and each
  c_(i+1) is the first maximizer of B_s over s > e_i with B_(c_(i+1)) > B_(e_i)),
  with depths d_i = a_(c_i), exits e_i = c_i + d_i, stretches
  G_i = c_(i+1) - e_i, clearances Q_i = 3 d_(i+1) - 2 G_i, and least
  clearance q = min_(i < k) Q_i. Let C_r(u) be the set of odd x beginning a
  chain of r hops with q >= u, with r-th anchor depth d_r(x) = a_(c_r), and
  p_v = P(max_(t >= 1)(3 a_t - 2 t) >= v) for i.i.d. fair parity bits after an
  even bit at t = 0; put pi_d(u) = (p_u - p_(5d+1))/(1 - p_(5d+1)) and
  B_(k,u)(Y) = sum_(1 <= x <= Y, x in C_(k-1)(u)) (x + 1)^(-101/100) *
  (1_(C_k(u))(x) - pi_(d_(k-1)(x))(u)) for k >= 2.
  (a) CERTIFIED MOD-81 INVERSE-TREE LYAPUNOV BOUND: let W_t(z) =
  sum_gamma 3^(o(gamma)) over all inverse T-paths gamma of length t ending at
  z >= 1. An explicit 81-entry integer Lyapunov
  vector f_81 in [1, 3000]^81 certifies W_t(z) <= 3000 (3001/1000)^t for
  all z >= 1 and t >= 0. Consequently, for all X >= 1, real u >= 0, and
  integers t >= 0,
  #{1 <= n <= X : 3 v_2(T^t(n) + 1) - 2 t >= u} <=
  3000 e^3 (X + 1)(t + 1) 2^(-u/3 - eta_81 t),
  where eta_81 = 5/3 - log_2(3001/1000) = 0.08122334... > 812/10000
  (99.41% of the ceiling 5/3 - alpha = 0.08170416...).
  (b) SHARPENED THIN-SET AND UNIFORM CHAIN-DENSITY BOUNDS: there is an
  absolute constant K > 0 such that:
  (i) for every X >= 2, at most K X^(9764/10000) <= K X^(42/43) odd
  integers x <= X begin a chain with q >= 64 and
  k log_2(1 + q) > 1.01 log_2(x + 1);
  (ii) uniformly for all integers u >= 64, r >= 1, and all X >= 2,
  |#{x <= X : x in C_r(u)} - X f_r(u)| <= K X^(9769/10000) <= K X^(43/44),
  where f_r(u) is the fair-letter density of C_r(u); more generally, for any
  weight W(x) in [0, 1] determined by the parity word through exit e_r,
  |sum_(x <= X, x in C_r(u)) W(x) - X E[1_(C_r(u)) W]| <= K X^(9769/10000),
  and in particular for W(x) = pi_(d_r(x))(u) (whose fair-letter mean on
  C_r(u) is f_(r+1)(u)),
  |sum_(x <= X, x in C_r(u)) pi_(d_r(x))(u) - X f_(r+1)(u)| <= K X^(9769/10000).
  (c) FINITE-SEGMENT OCCUPATION AND SINGLE-ORBIT DRIFT BOUND: on every
  repeat-free segment x_(t_0), ..., x_(t_1 - 1) of any T-orbit,
  A(U) = #{t in [t_0, t_1) : x_t <= U} satisfies
  A(U) <= 12 U^(H_2(p_0)) <= 12 U^(19/20) for every real U >= 1
  (H_2(p_0) = 0.9499555271...). Consequently, on every chain [c_0, c_k)
  whose states are pairwise distinct positive integers with least
  clearance q >= 1, the even-step drift
  J = sum_(t in [c_0, c_k), x_t even) log_2(1 + 1/(x_t + 1)) satisfies
  0 < J <= K_0 (1 + q) 2^(-q/3) with an explicit absolute constant K_0.
  (d) INDEPENDENT FINITE AUDIT: certified 133-bit arb recursion confirms
  10^15 p_64 in [397364298, 397364299]; exact enumeration over
  1 <= x <= 131072 confirms [601, 33, 1] starts beginning chains of 1, 2,
  3 hops at u = 13; exact integer replay confirms the (p = 3, r = 2,
  a = 535) least-start witness has N = 2672, 2663-bit least bank, and
  exact next exit clearance 12 attained 3 steps after the deep exit
  (verified to 1 in 8044 steps); and certified literal signed sums B_(k,u)(Y)
  at Y = 2^17, u = 7 give 10^9 B_(2,7)(2^17) = 20287158.93... > 0 and
  10^9 B_(3,7)(2^17) = -6917603.25... < 0.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-08T22:53:40Z
---

# theory/g1_tower/L13622_lyapunov_clearance_density_and_drift

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13622_lyapunov_clearance_density_and_drift/_proof|_proof]]: Proof of L13622: explicit 81-entry integer Lyapunov vector mod 81,
exact piece-word and exit-value-weighted geometric sums at u >= 64,
three-case balance yielding thin-set 9764/10000 and density error
9769/10000, inductive finite-segment occupation A(U) <= 12 U^(H_2(p_0)),
explicit single-orbit drift bound, and finite audit.

[[theory/g1_tower/L13622_lyapunov_clearance_density_and_drift/evidence/_index|evidence/]]: Exact integer, Fraction, and 133-bit flint.arb verification for L13622:
all 81 Lyapunov checks, exact geometric sums W(6002/10000) and
W_exit(8556/10000), 3-case balance, occupation induction coefficient,
p_64 recursion, (p=3, r=2, a=535) witness to 1, and x <= 131072 audit.

***

**Certifies an 81-entry integer Lyapunov vector upgrading the
inverse-tree decay exponent to `eta_81 = 0.08122334... > 812/10000`,
more than doubles the clearance-inequality thin-set and uniform
chain-density power savings (`9764/10000 < 42/43` and
`9769/10000 < 43/44`), proves `A(U) <= 12 U^(H_2(p_0)) <= 12 U^(19/20)`
on every repeat-free orbit segment with explicit single-orbit drift
bound, and audits all un-rerun finite computations.**

## Statement

With the chain and clearance notation of the frontmatter (`a_t = v_2(x_t + 1)`,
`B_t = 3 a_t - 2 t`, pd anchors `c_0 < ... < c_k` with depths `d_i = a_(c_i)`,
exits `e_i = c_i + d_i`, `Q_i = 3 d_(i+1) - 2 G_i`, `q = min Q_i`, `C_r(u)`,
fair-letter exit law `p_v`, conditional exit weight
`pi_d(u) = (p_u - p_(5d+1))/(1 - p_(5d+1))`, and signed discrepancy
`B_(k,u)(Y) = sum_(1 <= x <= Y, x in C_(k-1)(u)) (x + 1)^(-101/100) (1_(C_k(u))(x) - pi_(d_(k-1)(x))(u))`):

- **(a) Certified mod-81 inverse-tree Lyapunov bound.** Summing
  `3^(o(gamma))` over all length-`t` inverse `T`-paths ending at `z >= 1`
  obeys `W_t(z) <= 3000 (3001/1000)^t` via an explicit 81-entry integer
  vector `f_81 in [1, 3000]^81`. Hence for all `X >= 1`, `u >= 0`, and
  `t >= 0`,
  `#{1 <= n <= X : 3 v_2(T^t(n) + 1) - 2 t >= u} <= 3000 e^3 (X + 1)(t + 1) 2^(-u/3 - eta_81 t)`
  with `eta_81 = 5/3 - log_2(3001/1000) = 0.08122334... > 812/10000`.
- **(b) Sharpened thin-set and uniform chain-density bounds.** For an
  absolute `K > 0`:
  1. at most `K X^(9764/10000) <= K X^(42/43)` odd `x <= X` begin a
     chain with `q >= 64` and `k log_2(1 + q) > 1.01 log_2(x + 1)`
     (sharpening `95/96`);
  2. uniformly in `u >= 64`, `r >= 1`, and `X >= 2`,
     `|#{x <= X : x in C_r(u)} - X f_r(u)| <= K X^(9769/10000) <= K X^(43/44)`
     (sharpening `96/97`); more generally, for any `[0, 1]`-valued weight `W`
     determined by the parity prefix through exit `e_r`,
     `|sum_(x <= X, x in C_r(u)) W(x) - X E[1_(C_r(u)) W]| <= K X^(9769/10000)`,
     and in particular
     `|sum_(x <= X, x in C_r(u)) pi_(d_r(x))(u) - X f_(r+1)(u)| <= K X^(9769/10000)`.
- **(c) Finite-segment occupation and explicit single-orbit drift.** On
  every repeat-free segment `x_(t_0), ..., x_(t_1 - 1)` of any
  `T`-orbit, `A(U) <= 12 U^(H_2(p_0)) <= 12 U^(19/20)` for all `U >= 1`
  (`H_2(p_0) = 0.9499555271...`, sharpening `39/40`). Consequently, on
  every repeat-free chain `[c_0, c_k)` with least clearance `q >= 1`,
  the even-step drift satisfies `0 < J <= K_0 (1 + q) 2^(-q/3)` with an
  explicit absolute constant `K_0`.
- **(d) Independent finite audit.** Certifies `10^15 p_64 in [397364298, 397364299]`,
  exact `u = 13` chain counts `[601, 33, 1]` on `1 <= x <= 131072`, the
  `(p = 3, r = 2, a = 535)` least-start witness (`N = 2672`, `2663`-bit
  least bank, exact max next clearance `12` at `+3` steps verified all
  the way to `1`), and literal signed sums at `Y = 2^17, u = 7`:
  `10^9 B_(2,7) = 20287158.93... > 0` and
  `10^9 B_(3,7) = -6917603.25... < 0`.

The complete proof is on [the proof page](_proof.md).

## What it says

This card independently proves, verifies, and more than doubles the
power savings of the previously unreviewed Second Report on
[[research/spine_potential/g1_tower_kill_l527/routes/clearance_inequality/_index|the clearance-inequality page]].
Three independent sharpenings combine: (i) lifting the inverse-tree
Lyapunov vector from mod `9` (`97/32`, `eta = 1/16 = 0.0625`) to an
81-entry integer vector mod `81` (`3001/1000`, `eta_81 = 0.08122334...`,
capturing `99.41%` of the theoretical ceiling `5/3 - alpha = 0.08170416...`);
(ii) replacing the loose `2/3` piece count and `(3/2)^b` exit bound by
exact geometric piece-word summation (`lambda = 6002/10000`) and
exit-value-weighted summation (`gamma = 8556/10000`) using the exact
bound `y_b < 2(X + 1) 3^(o(w)) 2^(-b)`; and (iii) tightening the
repeat-free finite-segment occupation bound from `O(U^(39/40))` to the
explicit entropy exponent `12 U^(H_2(p_0)) <= 12 U^(19/20)`.

## What it does not give

- **No proof of the clearance inequality on every orbit or of `L527`.**
  Thin-set and uniform density counts still exclude an exceptional set
  of starts of size `O(X^(9764/10000))`; deciding the signed discrepancy
  `B_(k,u)` on its full range (and `L527`) remains open.

## Standing

Proved, tier 0: author-recorded by Plasma AI. Zero corpus dependencies;
every analytic bound, integer Lyapunov check, and finite audit is
self-contained. No independent review is filed under the verification
contract, and no Lean declaration covers the claim.

**Area frame.**
[[theory/g1_tower/_index|The g1_tower chapter frames clearance-inequality density bounds, inverse-tree Lyapunov bounds, and single-orbit drift estimates]].

**Comparison-only references.**
[[research/spine_potential/g1_tower_kill_l527/routes/clearance_inequality/_index|clearance_inequality]]
records the original Second Report (`95/96`, `96/97`, `39/40`) that this
card certifies and sharpens;
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]]
provides a comparable occupation exponent for whole divergent orbits
rather than finite repeat-free segments.

## How to verify

Read [the proof page](_proof.md), then run the verification driver from
the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L13622_lyapunov_clearance_density_and_drift/evidence/main.py
```

The default full run completes in under two seconds and runs all 81
Lyapunov checks, exact geometric sums, 3-case balance, occupation
induction, `p_64`, the `(p=3, r=2, a=535)` witness to `1`, and the full
`x <= 131072` enumeration (`[601, 33, 1]` and `B_(2,7), B_(3,7)`). Pass
`--quick` (under 0.3 seconds) to run every certificate except the
`x <= 131072` loop.

## Roadmap

- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] Bound the signed discrepancy `B_(k,u)` on `x + 1 <= (1 + u)^(k / (s - theta))`
      using the sharpened `theta = 9769/10000` error exponent
