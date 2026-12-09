---
name: theory/spine_potential/L13607_separated_fourier_holder_occupation_wall
desc: |
  Universal multi-group separated Fourier-Holder barrier on Collatz
  occupation exponents: for every G >= 2 and p_1, ..., p_G >= 2 with
  sum 1/p_i = 1, the separated bound is capped at beta_FH = h/(2 - h) =
  0.9046812318... (gain eta_FH = 2 eta^*/(1 + eta^*) = 0.0953187681...
  < 1/10) attained at L^* = 2/(2 - h); plus Hausdorff-Young and
  L^p-L^4 anti-flatness floors for 1 <= p < 2.
tags: []
sources: []
id: L13607
statement: |
  Let alpha = log_2 3, theta = 1/alpha, H_2(p) = -p log_2 p -
  (1 - p) log_2(1 - p), h = H_2(theta) = 0.9499555271..., and
  eta^* = 1 - h = 0.0500444728... For integers M >= 1 and G >= 2, let
  W_1, ..., W_G be finite nonempty sets with integer-valued count
  functions N_i: Z/M Z -> Z_(>=0) summing to |W_i|, discrete Fourier
  transform Nhat_i(xi) = sum_(beta mod M) N_i(beta) e(-xi beta / M),
  uniform probability measure mu_M on Z/M Z, and separated
  Fourier-Holder bound B_FH(N_1, ..., N_G; p_1, ..., p_G) =
  prod_(i=1)^G ||Nhat_i||_(L^(p_i)(mu_M)).
  (a) FINITE LOWER BOUND (p_i >= 2): for every M >= 1, G >= 2,
  nonempty W_1, ..., W_G, and p_1, ..., p_G in [2, inf] with
  sum_(i=1)^G 1/p_i = 1 (1/inf = 0),
  B_FH(N_1, ..., N_G; p_1, ..., p_G) >= max((1/M) prod_(i=1)^G |W_i|,
  prod_(i=1)^G |W_i|^(1/2)).
  (b) ASYMPTOTIC BARRIER ACROSS ALL L > 1: for real L > 1, integers
  H >= 1, q = floor(L H), M = 2^(q - H), and G-group decompositions
  with prod_(i=1)^G |W_i| >= 2^((L h - eps_H) H) (eps_H -> 0), every
  p_1, ..., p_G in [2, inf] with sum 1/p_i = 1 satisfies
  liminf_(H -> inf) (log_2 B_FH)/H >= max(1 - L eta^*, (L/2) h) >=
  h/(2 - h) = 0.9046812318..., with unique minimum over L > 1 at
  L^* = 2/(2 - h) = 1.9046812318...; equivalently the gain is capped
  at eta_FH = 2 eta^*/(1 + eta^*) = 0.0953187681... < 1/10.
  (c) ASYMMETRIC REGIME (1 <= p < 2): for every M >= 1, integer-valued
  N: Z/M Z -> Z_(>=0) with sum N = |W| >= 1, and p in [1, 2),
  (1) ||Nhat||_(L^p(mu_M)) >= |W|^(1 - 1/p) (Hausdorff-Young floor);
  (2) ||Nhat||_(L^p(mu_M)) >= |W|^(1/2) (|W|^(1/2) /
  ||Nhat||_(L^4(mu_M)))^(2(2 - p)/p) (L^p-L^4 anti-flatness floor).
  [map: occupation exponent barriers]
status: proved
tier: 0
depends_on: []
created: 2026-12-07T09:42:30Z
updated: 2026-12-09T08:08:24Z
---

# theory/spine_potential/L13607_separated_fourier_holder_occupation_wall

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13607_separated_fourier_holder_occupation_wall/_proof|_proof]]: Self-contained proof of L13607: zero-frequency and Parseval lower
bounds for p_i >= 2, horizon optimization at L^* = 2/(2 - h), and
Hausdorff-Young plus L^p-L^4 interpolation for 1 <= p < 2.

[[theory/spine_potential/L13607_separated_fourier_holder_occupation_wall/evidence/_index|evidence/]]: 256-bit arb constant certification and direct finite checks for
L13607 across 7 Holder tuples (p_i >= 2, incl. inf) and 1 <= p < 2
Hausdorff-Young and L^p-L^4 interpolation bounds.

***

**Universal barrier for all multi-group (`G >= 2`) separated
Fourier–Hölder occupation-exponent bounds with `p_i >= 2`: the
exponent is strictly capped at `beta_FH = h/(2 - h) = 0.9046812318...`
(gain `eta_FH = 2 eta^*/(1 + eta^*) = 0.0953187681... < 1/10`) across
every horizon `L > 1`, with complementary Hausdorff–Young and
`L^p`–`L^4` anti-flatness lower bounds for `1 <= p < 2`.**

## Statement

Let `alpha = log_2 3`, `theta = 1/alpha`,
`h = H_2(theta) = 0.9499555271...`, and
`eta^* = 1 - h = 0.0500444728...` For integers `M >= 1` and `G >= 2`,
let `W_1, ..., W_G` be finite nonempty sets with integer-valued count
functions `N_i: Z/M Z -> Z_(>=0)` (`sum N_i = |W_i|`), DFT
`Nhat_i(xi) = sum_(beta mod M) N_i(beta) e(-xi beta / M)`, uniform
probability measure `mu_M` on `Z/M Z`, and separated Fourier–Hölder
upper bound `B_FH = prod_(i=1)^G ||Nhat_i||_(L^(p_i)(mu_M))`.

- **(a) Exact finite lower bound (`p_i >= 2`).** For every `M >= 1`,
  `G >= 2`, and `p_1, ..., p_G in [2, inf]` with `sum 1/p_i = 1`:
  `B_FH >= max((1/M) prod |W_i|, prod |W_i|^(1/2))`.
- **(b) Asymptotic Collatz barrier across all `L > 1`.** For `L > 1`,
  `q = floor(L H)`, `M = 2^(q - H)`, and any `G`-group decomposition
  with `prod |W_i| >= 2^((L h - eps_H) H)` (`eps_H -> 0`),
  `liminf_(H -> inf) (log_2 B_FH)/H >= max(1 - L eta^*, (L/2) h) >= h/(2 - h) = 0.9046812318...`,
  attained uniquely at `L^* = 2/(2 - h) = 1.9046812318...`, capping the
  occupation gain at `eta_FH = 2 eta^*/(1 + eta^*) = 0.0953187681... < 1/10`.
- **(c) Asymmetric regime (`1 <= p < 2`).** For any integer-valued
  `N: Z/M Z -> Z_(>=0)` (`sum N = |W| >= 1`) and `p in [1, 2)`:
  1. `||Nhat||_(L^p(mu_M)) >= |W|^(1 - 1/p)` (sharp for cosets, and for
     intervals up to a `log |W|` factor at `p = 1`);
  2. `||Nhat||_(L^p(mu_M)) >= |W|^(1/2) (|W|^(1/2) / ||Nhat||_(L^4(mu_M)))^(2(2 - p)/p)`.

The complete proof is on [the proof page](_proof.md).

## What it says

In the two-group (`G = 2`, `p_1 = p_2 = 2`) Fourier–Parseval scheme of
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]]
and any multi-group Hölder generalization with `p_i >= 2`, separating
the `G` Fourier factors discards all cross-group phase cancellation.
Clause (b) proves that this separation alone enforces an absolute
occupation-exponent ceiling `beta >= h/(2 - h) = 0.9046812318...`
(gain `eta <= 0.0953187681... < 1/10`, far short of `eta >= 1/2` or
`L980`'s target), regardless of `G`, the choice of `p_i >= 2`, the
word partition, the horizon `L > 1`, or the strength of any Diophantine
bound plugged into individual groups. Clause (c) shows that breaking
the `|W|^(1/2)` diagonal floor via `1 <= p < 2` requires proving
exponential additive anti-flatness (`||Nhat||_(L^4) >> |W|^(1/2)`).
The sharper global ceiling specific to `L13533`'s Base-2 moment scheme
is established on
[[theory/spine_potential/L13608_global_l13533_base2_moment_ceiling/_index|L13608]].

## Standing

**Proved, tier 0.** Completely self-contained (`depends_on: []`).

## Scope

Limits separated multi-group Fourier–Hölder upper bounds; does not
obstruct non-separated bounds that retain phase cancellation across
groups (or non-Fourier approaches to
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]]).

## Evidence

[The evidence script](evidence/main.py) certifies all constants
(`h`, `eta^*`, `beta_FH`, `eta_FH`, `L^*`) in 256-bit `flint.arb` and
directly checks the finite inequalities of clauses (a) and (c) across
7 Hölder tuples (`p_i >= 2`, including `p = inf`) and `p in {1, 1.25,
1.5, 1.75}` on interval, point-mass, sparse, and dense integer count
vectors.

## Roadmap

- [ ] Independent adversarial verification under `docs/verification.md` for tier-1 promotion (zero-import).
- [ ] Develop non-separated phase-retaining bounds or non-Fourier occupation methods to bypass the separated Fourier–Hölder ceiling toward [[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]].
