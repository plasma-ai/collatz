---
name: theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219
desc: |
  Every finite pairwise-distinct positive shortcut orbit segment has at
  most C V^(9219/10000) terms <= V, unconditionally, via L13533 + L13609
  fed by L13630 Base-2 and L13631 Base-3 spectral transfer operators.
  Gives divergent occupation gain eta = 781/10000 = 0.0781 (surpassing
  L13608's infinite-b Base-2 ceiling 0.0771), window-maximum exponent
  > 13/12, reciprocal convergence at s = 12/13, and L12950 slope > 1/12.
tags: []
sources: []
id: L13632
statement: |
  T is the shortcut map on positive integers: T(x) = x/2 for even x and
  T(x) = (3x + 1)/2 for odd x. Put beta = 9219/10000 and
  eta = 1 - beta = 781/10000.
  (a) PAIRWISE-DISTINCT VISIT BOUND: there is an absolute constant C >= 1,
  not effective, such that every finite list x_0, x_1, ..., x_M of pairwise
  distinct positive integers with x_(i+1) = T(x_i) for all 0 <= i < M
  satisfies #{0 <= i <= M : x_i <= V} <= C V^(9219/10000) for every real
  V >= 1.
  (b) DIVERGENT OCCUPATION: with the same constant C, every divergent
  positive T-orbit (x_t)_(t>=0) satisfies
  A(V) = #{t >= 0 : x_t <= V} <= C V^(1 - 781/10000) = C V^(9219/10000)
  for every real V >= 1 (surpassing the global infinite-b Base-2 ceiling
  eta <= 0.0771 of L13608 by >= 0.0010).
  (c) WINDOW AND RUNNING MAXIMA: with the same constant C, every finite
  pairwise-distinct T-segment x_0, ..., x_M (and every divergent positive
  T-orbit) satisfies max_(s <= t <= s + N) x_t >= ((N + 1)/C)^(10000/9219)
  for every 0 <= s <= s + N <= M, with exponent
  10000/9219 = 1.0847163466... > 13/12 = 1.0833333333... .
  (d) RECIPROCAL POWER SUMS: with the same constant C, every divergent
  positive T-orbit (x_t)_(t>=0) and every real s > 9219/10000 (in particular
  s = 12/13 = 0.9230769230...) satisfy
  sum_(t>=0) x_t^(-s) <= C 2^(9219/10000) / (1 - 2^(-(s - 9219/10000))).
  (e) POSITIVE CYCLES: with the same constant C, every positive T-cycle of
  period P >= 1 has at most C V^(9219/10000) elements at most V for every
  real V >= 1, and maximum element at least (P/C)^(10000/9219).
  (f) PAID-EXCURSION SLOPE: under the coefficient-stopping hypotheses of
  L12950, every positive coefficient survivor satisfies
  Pi_m(H) >= (781/9219) log(H + 1) - c_m for a non-effective source
  constant c_m; its normalized liminf lower bound is
  781/9219 = 0.0847163466... > 1/12 = 0.0833333333... .
  The constant C of (a)-(e) and the constants c_m of (f) are not effective.
  Clause (a) uses L13533 clause (c), L13609 clause (e), L13630, and L13631
  (inheriting L13533's non-effective threshold from the finite-place
  rational Subspace theorem at places infinity, 2 and 3, as published).
  Clause (f) uses L12950.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L13533
  - L13609
  - L13630
  - L13631
  - L12950
created: 2026-12-07T12:19:40Z
updated: 2026-12-07T12:19:40Z
---

# theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_proof|_proof]]: Proof of L13632: simultaneous finite-block existence for the 273-pair
Base-2 (L13630) and 11-pair Base-3 (L13631) spectral menus, exact-integer
Lagrangian dual certification over 2810 multiplier intervals and 4000
density cells at L = 44/25 giving R_bar = 523769205109/10^12 and
nu < 9219/10000, orbit-charging induction via L13533 + L13609, and
corollaries (a)-(f) plus L13496 remark.

[[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/evidence/_index|evidence/]]: Zero-float exact integer and 256-bit flint.arb certification for L13632:
273 Base-2 spectral rates (d = 8, 9), 11 Base-3 zero-FFT spectral rates
(d = 5, 6), 2810 x 4000 exact integer Lagrangian dual certificate, and
retained summary asset for fast --quick verification.

***

**Every finite pairwise-distinct positive shortcut orbit segment spends at
most `C V^(9219/10000)` steps at values at most `V`, unconditionally,
achieving occupation gain `eta = 781/10000 = 0.0781` — strictly surpassing
the global infinite-`b` Base-2 ceiling `eta <= 0.0771` of `L13608` — and
raising window-maximum growth above `13/12`, reciprocal convergence to
`s = 12/13`, and `L12950` paid-excursion slope above `1/12`.**

## Statement

`T` is the shortcut map on positive integers (`T(x) = x/2` for even `x`,
`T(x) = (3x + 1)/2` for odd `x`). Put `beta = 9219/10000 = 0.9219` and
`eta = 1 - beta = 781/10000 = 0.0781`.

- **(a) Pairwise-distinct visit bound.** There is an absolute constant
  `C >= 1`, not effective, such that every finite list `x_0, ..., x_M` of
  pairwise distinct positive integers with `x_(i+1) = T(x_i)` for all
  `0 <= i < M` satisfies `#{0 <= i <= M : x_i <= V} <= C V^(9219/10000)`
  for every real `V >= 1`.
- **(b) Divergent occupation.** With the same constant `C`, every
  divergent positive `T`-orbit `(x_t)_(t>=0)` satisfies
  `A(V) = #{t >= 0 : x_t <= V} <= C V^(1 - 781/10000)` for every real
  `V >= 1`, strictly exceeding `L13608`'s infinite-`b` Base-2 ceiling
  `eta <= 0.0771` by at least `0.0010`.
- **(c) Window and running maxima.** With the same constant `C`, every
  finite pairwise-distinct `T`-segment `x_0, ..., x_M` (and every divergent
  positive `T`-orbit) satisfies
  `max_(s <= t <= s + N) x_t >= ((N + 1)/C)^(10000/9219)` for all
  `0 <= s <= s + N <= M`, with exponent
  `10000/9219 = 1.0847163466... > 13/12 = 1.0833333333...`.
- **(d) Reciprocal power sums.** With the same constant `C`, every
  divergent positive `T`-orbit `(x_t)_(t>=0)` and every real
  `s > 9219/10000` (in particular `s = 12/13 = 0.9230769230...`) satisfy
  `sum_(t>=0) x_t^(-s) <= C 2^(9219/10000) / (1 - 2^(-(s - 9219/10000)))`.
- **(e) Positive cycles.** With the same constant `C`, every positive
  `T`-cycle of period `P >= 1` has at most `C V^(9219/10000)` elements at
  most `V` for every real `V >= 1`, and maximum element at least
  `(P/C)^(10000/9219)`.
- **(f) Paid-excursion slope.** Under the coefficient-stopping hypotheses
  of `L12950`, every positive coefficient survivor satisfies
  `Pi_m(H) >= (781/9219) log(H + 1) - c_m` for a non-effective source
  constant `c_m`, raising the normalized `liminf` lower bound to
  `781/9219 = 0.0847163466... > 1/12 = 0.0833333333...`.

*Remark (comparison with `L13496`).* Substituting `eta = 781/10000` into
[[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496]]'s
flat-cycle margin exponent formula $\eta^2 / (1 - \eta)$ gives
`609961/92190000 = 0.0066163466... > 1/152 = 0.0065789473...` (up from
`528529/92730000 > 1/176` under `L13583`). `L13496` is cited for
comparison only and is not consumed by clauses (a)–(f).

The complete proof is on [the proof page](_proof.md).

## What it says

[[theory/spine_potential/L13608_global_l13533_base2_moment_ceiling/_index|L13608]]
proved that every Base-2 moment instantiation of
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]]
Clause (c) — at arbitrary finite block length $b$, arbitrary order menu,
and arbitrary horizon $L > 1$ — cannot surpass occupation gain
`eta = 0.0771` (`beta = 0.9229`). This claim breaks that infinite-$b$
Base-2 barrier unconditionally by fusing two finite-rank Collatz–Wielandt
spectral transfer operators inside
[[theory/spine_potential/L13609_base3_dual_submultiplicative_moments/_index|L13609]]
Clause (e)'s dual branch:

1. **Base-2 spectral menu (`L13630`):** `273` certified rates across `13`
   finite orders (`2` through `48`) and `21` rational tilts (`209` at
   $d = 8$, `64` at $d = 9$), each carrying `+10^(-8)` asymptotic slack.
2. **Base-3 spectral menu (`L13631`):** `11` zero-FFT certified rates for
   $k \in \{2, 3, 4\}$ (`2` at $d = 5$, `9` at $d = 6$), recovering the full
   $\alpha p u$ bits of $3$-adic dispersion at high odd-step density
   $p > \log_3 2$.
3. **Exact integer dual certificate (`2810 x 4000`):** at horizon
   `L = 44/25 = 1.76`, budget `g_L = 19/22`, threshold
   `p_0 = 63092/100000`, and reserve `e = 10^(-6)`, exact 64-bit integer
   arithmetic certifies
   `R_(44/25)^dual(p_0) <= 523769205109/10^12 = 0.523769205109`
   (attained on `[3709/8000, 9273/20000]` at `mu = 44029/100000`) and
   `nu = (44/25)(R_bar + 10^(-6)) = 5761472256199/6250000000000 = 0.92183556099184 < 9219/10000`.

Because the `+10^(-8)` slack guarantees concrete finite block lengths
$b_2, b_3 \ge 1$ where every spectral bound holds strictly, `L13533`
Clause (c) and `L13609` Clause (e) apply verbatim with zero extra
Subspace-theorem assumptions.

## What it does not give

- **Nothing effective at any explicit scale.** Clauses (a)–(f) inherit the
  non-effective threshold $h_0$ of `L13533` Clause (c) (finite-place
  rational Subspace theorem). For explicit constants valid at every
  $V \ge 1$,
  [[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980 (`eta* = 0.0500444...`)]]
  remains the best held effective bound.
- **No exclusion of divergent orbits or nontrivial cycles.** All clauses
  bound visit counts and growth rates on any hypothetical divergent orbit,
  positive cycle, or survivor.
- **Dual-architecture ceiling.** Even with exact infinite-$b$ Base-2 and
  Base-3 spectral moments combined, two-group separated Cauchy–Schwarz
  remains capped below the `L13607` separated Fourier–Hölder barrier
  `eta < 0.095318...` (and dual Base-2 + Base-3 moments cap near `0.0826`).

## What was on file and what is new

- **On file:** `L980` (`beta = H_2(log_3 2) = 0.9499555...`, effective);
  `L13531` clause (d) (`beta = 0.94932`);
  [[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583]]
  (`beta = 9273/10000`, `eta = 727/10000`, window-max `> 14/13`,
  excursion slope `> 1/13`); `L13608` (proving every Base-2 `L13533`
  instantiation obeys `eta <= 0.0771`); and `L13609` (Base-3 dual
  submultiplicativity and `b = 12` pointwise separation).
- **New here:** unconditional `beta = 9219/10000` (`eta = 781/10000`),
  lowering `beta` by `0.0054` beyond `L13583`, breaking `L13608`'s global
  infinite-`b` Base-2 ceiling `0.0771`, crossing `13/12` in window-maximum
  growth, `12/13` in reciprocal convergence, and `1/12` in `L12950` slope.

## Standing

Proved, tier 0: author-recorded by Plasma AI. No tier-granting review
record is filed under the verification contract, and no Lean declaration
covers this claim.

**Dependency roles.**

- [[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533 (tier 0)]]
  supplies Clause (c)'s local high-density count and dual representation.
- [[theory/spine_potential/L13609_base3_dual_submultiplicative_moments/_index|L13609 (tier 0)]]
  supplies Clause (e)'s drop-in Base-3 dual integration inside `L13533`.
- [[theory/spine_potential/L13630_base2_spectral_transfer_operator/_index|L13630 (tier 0)]]
  and
  [[theory/spine_potential/L13631_base3_spectral_transfer_operator/_index|L13631 (tier 0)]]
  supply the finite-rank Base-2 and Base-3 Collatz–Wielandt spectral bounds
  and finite-block existence with strict slack.
- [[theory/spine_potential/paid_excursion/L12950_entropy_visit_bound/_index|L12950 (tier 0)]]
  supplies the paid-excursion deduction in clause (f).

## How to verify

Read [the proof page](_proof.md), then run the verification driver from
the repository root:

```sh
uv run --no-sync python \
    wiki/theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/evidence/main.py --quick
```

Pass `--quick` (under ten seconds) to verify all fundamental constants,
every retained Base-3 and Base-2 sample certificate conversion in 256-bit
`flint.arb`, live zero-float exact certifications at `d = 8` (Base-2) and
`d = 5` (Base-3), and every exact rational bound of clauses (a)–(f). Omit
`--quick` (~5.5 minutes) to recompute all `273` Base-2 rates (`d = 8, 9`),
all `11` Base-3 rates (`d = 5, 6`), and the full `2810 x 4000` exact
integer dual certificate from scratch.

## Roadmap

- [ ] Independent fresh-context verification record (tier 1)
- [ ] Extend beyond two-group separated Cauchy–Schwarz past `L13607`
