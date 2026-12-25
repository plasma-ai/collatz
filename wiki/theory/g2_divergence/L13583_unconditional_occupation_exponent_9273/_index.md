---
name: theory/g2_divergence/L13583_unconditional_occupation_exponent_9273
desc: |
  Every finite pairwise-distinct positive shortcut orbit segment has at
  most C V^(9273/10000) terms at most V, unconditionally, via L13533
  clauses (b)-(c) at horizon 87/50 and block 80 = lcm(8, 16, 20). Gives
  divergent occupation exponent 727/10000, window-maximum exponent above
  14/13, reciprocal convergence for s > 9273/10000, positive-cycle visit
  bounds, and L12950 excursion slope above 1/13. Constants are not
  effective.
tags: []
sources: []
id: L13583
statement: |
  T is the shortcut map on the positive integers: T(x) = x/2 for even x
  and T(x) = (3x + 1)/2 for odd x. Put beta = 9273/10000 and
  eta = 1 - beta = 727/10000.
  (a) PAIRWISE-DISTINCT VISIT BOUND: there is an absolute constant
  C >= 1, not effective, such that every finite list x_0, x_1, ..., x_M
  of pairwise distinct positive integers with x_(i+1) = T(x_i) for all
  0 <= i < M satisfies #{0 <= i <= M : x_i <= V} <= C V^beta for every
  real V >= 1.
  (b) DIVERGENT OCCUPATION: with the same constant C, every divergent
  positive T-orbit (x_t)_(t>=0) satisfies
  A(V) = #{t >= 0 : x_t <= V} <= C V^(1 - eta) = C V^(9273/10000) for
  every real V >= 1.
  (c) WINDOW AND RUNNING MAXIMA: with the same constant C, every finite
  pairwise-distinct T-segment x_0, ..., x_M (and every divergent
  positive T-orbit) satisfies
  max_(s <= t <= s + N) x_t >= ((N + 1)/C)^(10000/9273) for every
  0 <= s <= s + N <= M; the growth exponent 10000/9273 strictly exceeds
  14/13.
  (d) RECIPROCAL POWER SUMS: with the same constant C, every divergent
  positive T-orbit (x_t)_(t>=0) and every real s > 9273/10000 (in
  particular s = 13/14) satisfy
  sum_(t>=0) x_t^(-s) <= C 2^(9273/10000) / (1 - 2^(-(s - 9273/10000))).
  (e) POSITIVE CYCLES: with the same constant C, every positive T-cycle
  of period P >= 1 has at most C V^(9273/10000) elements at most V for
  every real V >= 1, and maximum element at least (P/C)^(10000/9273).
  (f) PAID-EXCURSION SLOPE: under the coefficient-stopping hypotheses of
  L12950, every positive coefficient survivor satisfies
  Pi_m(H) >= (727/9273) log(H + 1) - c_m for a non-effective source
  constant c_m; in particular its normalized liminf is at least
  727/9273 > 1/13.
  The constant C of (a)-(e) and the constants c_m of (f) are not
  effective. Clause (a) uses L13533 clauses (b) and (c), whose threshold
  rests on the finite-place rational Subspace theorem in d + 1 variables
  at the places infinity, 2 and 3, as published. Clause (f) uses L12950.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13533, L12950]
created: 2026-12-07T08:47:43Z
updated: 2026-12-24T10:51:36Z
---

# theory/g2_divergence/L13583_unconditional_occupation_exponent_9273

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_proof|_proof]]: Proof of L13583: block-divisor lifting to b = 80 = lcm(8, 16, 20),
Lagrangian dual convexity upper bounds over 2765 multiplier intervals
and 4000 density cells certifying R_(87/50)(63092/100000) <=
0.532916705751, orbit-charging recurrence and strong induction giving
C V^(9273/10000), and consequences for divergent orbits, window
maxima, reciprocal sums, positive cycles, and L12950 excursion slopes.

[[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/evidence/_index|evidence/]]: Exact integer and 256-bit ball-arithmetic certificate for L13583:
flint.nmod_poly correlation tables at block lengths 8, 16 and 20,
exact integer moments and arb upper bounds, cross-check against
L13537 at b = 16, and exact integer Lagrangian dual certification over
2765 multiplier intervals and 4000 density cells certifying
R_(87/50)(63092/100000) <= 532916705751/10^12 and nu < 9273/10000.

***

**Every finite pairwise-distinct positive shortcut orbit segment spends at
most `C V^(9273/10000)` steps at values at most `V`, unconditionally,
with a non-effective absolute constant `C`.**

## Statement

`T` is the shortcut map on the positive integers: `T(x) = x/2` for even
`x` and `T(x) = (3x + 1)/2` for odd `x`. Put `beta = 9273/10000 = 0.9273`
and `eta = 1 - beta = 727/10000 = 0.0727`.

- **(a) Pairwise-distinct visit bound.** There is an absolute constant
  `C >= 1`, not effective, such that every finite list
  `x_0, x_1, ..., x_M` of pairwise distinct positive integers with
  `x_(i+1) = T(x_i)` for all `0 <= i < M` satisfies
  `#{0 <= i <= M : x_i <= V} <= C V^(9273/10000)` for every real
  `V >= 1`.
- **(b) Divergent occupation.** With the same constant `C`, every
  divergent positive `T`-orbit `(x_t)_(t>=0)` satisfies
  `A(V) = #{t >= 0 : x_t <= V} <= C V^(1 - 727/10000)` for every real
  `V >= 1`.
- **(c) Window and running maxima.** With the same constant `C`, every
  finite pairwise-distinct `T`-segment `x_0, ..., x_M` (and every
  divergent positive `T`-orbit) satisfies
  `max_(s <= t <= s + N) x_t >= ((N + 1)/C)^(10000/9273)` for all
  `0 <= s <= s + N <= M`, with exponent
  `10000/9273 = 1.07839965... > 14/13 = 1.07692307...`.
- **(d) Reciprocal power sums.** With the same constant `C`, every
  divergent positive `T`-orbit `(x_t)_(t>=0)` and every real
  `s > 9273/10000` (in particular `s = 13/14 = 0.92857142...`) satisfy
  `sum_(t>=0) x_t^(-s) <= C 2^(9273/10000) / (1 - 2^(-(s - 9273/10000)))`.
- **(e) Positive cycles.** With the same constant `C`, every positive
  `T`-cycle of period `P >= 1` has at most `C V^(9273/10000)` elements
  at most `V` for every real `V >= 1`, and maximum element at least
  `(P/C)^(10000/9273)`.
- **(f) Paid-excursion slope.** Under the coefficient-stopping
  hypotheses of `L12950`, every positive coefficient survivor satisfies
  `Pi_m(H) >= (727/9273) log(H + 1) - c_m` for a non-effective source
  constant `c_m`, raising the normalized `liminf` lower bound to
  `727/9273 = 0.07839965... > 1/13 = 0.07692307...`.

The constant `C` of (a)-(e) and the constants `c_m` of (f) are not
effective. The complete argument is on [the proof page](_proof.md).

## What it says

Reading `q = floor((87/50) h)` parity steps of every integer in
`[0, 2^h)` lets
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533, clause (c)]],
bound the count of integers in `[0, 2^h)` with odd-step density at least
`p_0 = 63092/100000 < log_3 2` by `2^(q (R_L(p_0) + e))` for all large
`h`. Using exact block moments at lengths `b' = 8, 16, 20` (all dividing
`b = 80`), finite orders `2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 24, 32`, and
an exact-integer Lagrangian dual certificate over `2765` contiguous
multiplier intervals and `4000` density cells, the certified rate is
`R_(87/50)(63092/100000) <= 532916705751/10^12 = 0.532916705751`. With
reserve `e = 10^(-6)`, this gives
`nu = (87/50)(R_bar + e) = 46363840400337/50000000000000 = 0.92727680800674 < 9273/10000`.

Every orbit state below `2^h` either lies in the last `q` steps, has
high odd density `a_q(x) >= p_0 q` (at most `2^(nu h)` distinct values),
or drops below `2^(rho_0 h + 2)` within `q` steps with
`rho_0 < 1` (either via an odd term below `2^(9h/10)` or via the product
bound at time `q`). Strong induction over `h` yields `C V^(9273/10000)`
with no extra Subspace-theorem invocation beyond `L13533`.

## What it does not give

- **Nothing effective at any explicit scale.** `L13533` clause (c)'s
  threshold `h_0` inherits the non-effective threshold of the finite-place
  rational Subspace theorem, so neither `C` nor `c_m` can be computed
  from this proof. For explicit constants valid at every `V >= 1`,
  [[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980 remains the strongest effective bound in the corpus (`eta* = 0.0500444...`, `C* = 9.0222...`)]].
- **No exclusion of divergent orbits or nontrivial cycles.** All clauses
  bound visit counts and growth rates on any hypothetical divergent
  orbit, positive cycle, or coefficient survivor; none asserts or rules
  out existence.
- **No quadratic growth or sub-polynomial occupation.** Clause (b) does
  not approach `eta >= 1/2` or `A(V) = V^(o(1))`, and does not move the
  guarded-count threshold, which is `21/64` in `L13529` and `1/2` by
  [[theory/spine_potential/L15000_depth_count_threshold_one_half/_index|L15000 (tier 0), with a stronger predecessor count]],
  toward `L527`.
- **Architecture ceiling.** Even under an idealized flat-difference model
  (`b = infinity`, continuous orders `k >= 1`, zero Collatz correlation
  excess), `L13533`'s two-group Cauchy-Schwarz architecture caps near
  `eta = 0.07599...` at `L = 87/50` and `eta = 0.07769...` across all
  horizons `L > 1` (falling past `L = 2` because `S_infinity = H_2/2`).
  The certified exponent `eta = 727/10000 = 0.0727` captures more than
  `93%` of that ceiling; reaching significantly larger gains requires an
  input beyond two-group joint projection.

## What was on file and what is new

Before this claim, three unconditional visit bounds and one conditional
benchmark stood on file:

- [[theory/spine_potential/paid_excursion/L12950_entropy_visit_bound/_index|L12950 (tier 0)]]
  gives every exponent `beta > H_2(log_3 2) = 0.9499555...` (explicitly
  `20/21`), with effective constants, and normalized excursion slope
  lower bound `1/H_2(log_3 2) - 1 = 0.0526808...`.
- [[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980 (tier 0)]]
  achieves the exact entropy threshold `beta = H_2(log_3 2) = 0.9499555...`
  (`eta* = 0.0500444...`, window-maximum exponent `1/h = 1.0526808... > 20/19`)
  for divergent orbits with the explicit constant `C* = 9.0222...` and no
  threshold.
- [[theory/spine_potential/L13531_two_parity_windows_half_floor/_index|L13531, clause (d) (tier 0)]]
  gives the first unconditional exponent strictly below `H_2(log_3 2)`
  for pairwise-distinct lists: `beta = 0.94932` (`eta = 0.05068`,
  excursion slope `0.0533855...`), with a non-effective constant from the
  two-variable Subspace theorem.
- On [[research/g2_divergence/occupation_exponent_l980/_index|the occupation-exponent research page]],
  Step 3b(vii) reports that the open claim
  [[theory/models_computation/tao_power_rate/L1162_uniform_odd_core_decay/_index|L1162]]
  would imply every effective gain `eta < eta*/(1 - a*) = 0.0709208...`
  (`beta > 0.929079...`).

This claim lowers the unconditional visit exponent from `0.94932` to
`9273/10000 = 0.9273` (`eta = 727/10000 = 0.0727`), multiplying the gain
past `H_2(log_3 2)` by more than `35` over `L13531` (d) and surpassing
even the conditional `L1162` ceiling `0.0709208...` unconditionally. For
the complementary effective route (seeking explicit constants at every
`V >= 1`), see
[[theory/g2_divergence/L13584_tilt_free_geom_and_l2_energy_bridges/_index|L13584]]
and
[[theory/g2_divergence/L13585_two_copy_collision_and_exceptional_set_bridges/_index|L13585]].

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review is
filed under the verification contract, and no Lean declaration covers the
claim.

**Area frame.**
[[theory/g2_divergence/_index|The g2_divergence chapter frames occupation exponents and growth rates of divergent shortcut orbits]].

**Where the bound is not effective.** Clause (a) invokes `L13533` clause
(c), whose threshold `h_0` comes from Corvaja-Zannier's finite-place
rational Subspace theorem and cannot be computed from it. Clauses (b)-(f)
inherit the same non-effective constant `C`. The finite certificate of
Proposition 1.4 in [the proof page](_proof.md) is fully effective and
exact.

**Dependency roles.**

- [[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533 (tier 0) supplies block-moment submultiplicativity (clause (b)), the local high-density count on `[0, 2^h)` (clause (c)), and the dual representation of `R_L(p_0)` (Corollary 5.2 of its proof)]].
  Through `L13533`, the argument inherits `L118`, `L13528`, `L13531`
  (Lemmas 1.1-1.3 of its proof), and the finite-place rational Subspace
  theorem in `d + 1` variables at the places `infinity`, `2` and `3`
  (held in the library at read status *claims checked*).
- [[theory/spine_potential/paid_excursion/L12950_entropy_visit_bound/_index|L12950 (tier 0) supplies the original-source excursion deduction from a pairwise-distinct visit bound `C_theta V^theta` to `Pi_m(H) >= (1/theta - 1) log(H + 1) - c_(m,theta)`]],
  used in clause (f) with `theta = 9273/10000`. Through `L12950`, clause
  (f) inherits the coefficient-stopping setup of `L6000` and `L6001`.

**Comparison-only references.** `L980`, `L1162`, `L13529`, `L13531`
clause (d), and
[[theory/spine_potential/L13537_guarded_count_horizon_171/_index|L13537 (whose retained `b = 16` moment table cross-checks the `b = 16` rates computed here)]]
are cited for comparison or independent computational cross-checking; no
proof step consumes them.

## How to verify

Read [the proof page](_proof.md), then run the executable certificate
from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/evidence/main.py
```

The default full run recomputes the exact `flint.nmod_poly` correlation
tables at `b' = 8, 16, 20`, all exact integer moments, all 256-bit
`flint.arb` bounds, and the entire `2765`-interval by `4000`-cell exact
integer dual certificate in under two minutes. Pass `--quick` for a
reduced run (under ten seconds) that recomputes `b' = 8` live, reads the
retained `b' = 16` and `b' = 20` moment tables, and runs the complete
exact-integer dual certificate.

## Roadmap

- [ ] Independent fresh-context adversarial verification of `L13583` and
      its `L13533` dependency chain (tier 1)
- [ ] Effective occupation exponent strictly above `eta* = 0.0500444...`
      with explicit constants valid at every `V >= 1` (see
      [[theory/g2_divergence/L13584_tilt_free_geom_and_l2_energy_bridges/_index|L13584]],
      [[theory/g2_divergence/L13585_two_copy_collision_and_exceptional_set_bridges/_index|L13585]],
      and [[research/g2_divergence/occupation_exponent_l980/_index|the occupation-exponent research page]])
- [ ] Sharper unconditional exponents beyond the `L13533` two-group
      flat-difference ceiling (`eta < 0.0777`)
