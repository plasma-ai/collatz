---
name: theory/g2_divergence/L13635_spectral_fixed_lag_return_9219
desc: |
  Unconditional dual-spectral fixed-lag return upgrade via L13632
  (beta = 9219/10000) in L13617: breaks omega = 10000/19219 > 13/25 and
  tau = 14219/19219 < 37/50 simultaneously for every eightfold band
  witness on a divergent odd-Collatz orbit, with L328 lag floor
  50000/2556127 and L13504 lag ceiling d_8 omega = 0.3228129755... .
tags: []
sources: []
id: L13635
statement: |
  Let O(z) = (3z + 1)/2^(e(z)) be the odd Collatz map on odd positive
  integers, alpha = log_2 3, and consider any witness of eightfold
  square-root band residence on a divergent orbit (z_t) of O (as in
  L13617). Put beta = 9219/10000, omega = 1/(1 + beta) = 10000/19219,
  and tau = 1 - omega/2 = 14219/19219.
  (a) FIXED-LAG RETURN UPGRADE: unconditionally (via L13632 and L13617
  clause (a)), for every witness on a divergent orbit (z_t) and every
  fixed omega' in (0, 10000/19219], at each X of the witness there exist
  a dyadic scale Y = 2^m in (X^(1/4)/2, X], integers h >= 1 and s, and at
  least N^(1 - o(1)) >= Y^(1/2 - o(1)) distinct odd values z in [Y, 2Y) of
  the stretch such that z and O^h(z) lie in the same half of [Y, 2Y) with
  common halving sum s, h <= N^(omega' + o(1)), |h alpha - s| <=
  N^(-omega' + o(1)), 0 <= O^h(z) - (3^h / 2^s) z <= Y N^(-omega' + o(1)),
  and 0 < |O^h(z) - z| <= Y N^(-omega' + o(1)) <= Y^(1 - omega'/2 + o(1)),
  with unbounded scales Y. At omega' = omega,
  omega = 10000/19219 = 0.5203184348... > 13/25 = 0.52 and
  tau = 14219/19219 = 0.7398407825... < 37/50 = 0.74.
  (b) SHARPENED LAG RANGE: restricting centers to good windows of radius
  ceil(K n) (K >= 2, n = ceil(log_3(8 Y))) as in L13504, Rhin's effective
  measure L328 (kappa = 133/10) and L13504 clause (a)
  (d_8 = 354/(360 alpha) = 0.6204142576...) confine the common lag at
  omega' = omega to Y^(omega/(2 kappa) - o(1)) <= h <= Y^(d_8 omega + o(1)),
  where omega/(2 kappa) = 50000/2556127 = 0.0195608434... and
  d_8 omega = 0.3228129755... .
  The occupation constant from L13632 is not effective (inheriting L13533's
  Subspace threshold); the upper lag bound in (b) inherits L13504's
  dependence on the published Subspace theorem.
  [map: odd map O]
status: proved
tier: 0
depends_on:
  - L13617
  - L13632
  - L328
  - L13504
created: 2026-12-07T12:19:40Z
updated: 2026-12-07T13:20:25Z
---

# theory/g2_divergence/L13635_spectral_fixed_lag_return_9219

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13635_spectral_fixed_lag_return_9219/_proof|_proof]]: Proof of L13635: instantiation of L13617 clause (a) with L13632's
unconditional occupation exponent beta = 9219/10000, breaking omega > 13/25
and tau < 37/50 simultaneously, together with the L328 lower lag bound
50000/2556127 and L13504 upper lag bound d_8 omega.

[[theory/g2_divergence/L13635_spectral_fixed_lag_return_9219/evidence/_index|evidence/]]: Exact rational and 256-bit flint.arb verification for L13635: certifies
omega = 10000/19219 > 13/25, tau = 14219/19219 < 37/50,
omega/(2 kappa) = 50000/2556127, and d_8 omega = 0.3228129755... against
both L13617 (L13583) and L980 baselines.

***

**Instantiating `L13617` with `L13632`'s dual-spectral occupation exponent
`beta = 9219/10000` unconditionally breaks two rational barriers at once for
eightfold band-residence witnesses: `omega = 10000/19219 > 13/25` and
`tau = 14219/19219 < 37/50`, tightening the return gap to
`Y^(0.7398407825... + o(1))` and raising the `L328` lag floor to
`50000/2556127 = 0.0195608434...`.**

## Statement

Let `O(z) = (3z + 1)/2^(e(z))` be the odd Collatz map on odd positive
integers, `alpha = log_2 3`, and consider any witness of eightfold
square-root band residence on a divergent orbit `(z_t)` of `O` (with
stretches of `N >= c sqrt(X)` values in `[1, X]` and `D_0 = o(N)` outside
the width-8 band system `U`, as in
[[theory/g2_divergence/L13617_parametric_fixed_lag_return/_index|L13617]]).
Put `beta = 9219/10000`, `omega = 1/(1 + beta) = 10000/19219`, and
`tau = 1 - omega/2 = 14219/19219`.

- **(a) Fixed-lag return upgrade.** Unconditionally, for every witness on
  a divergent orbit `(z_t)` and every fixed `omega' in (0, 10000/19219]`,
  at each `X` of the witness there exist a dyadic scale
  `Y = 2^m in (X^(1/4)/2, X]`, integers `h >= 1` and `s`, and at least
  `N^(1 - o(1)) >= Y^(1/2 - o(1))` distinct odd values `z in [Y, 2Y)` of
  the stretch such that:
  1. `z` and `O^h(z)` lie in the same half (`[Y, sqrt(2) Y)` or
     `[sqrt(2) Y, 2Y)`) of `[Y, 2Y)`, with common halving sum `s`;
  2. `h <= N^(omega' + o(1))`, `|h alpha - s| <= N^(-omega' + o(1))`,
     `0 <= O^h(z) - (3^h / 2^s) z <= Y N^(-omega' + o(1))`, and
     `0 < |O^h(z) - z| <= Y N^(-omega' + o(1)) <= Y^(1 - omega'/2 + o(1))`.
  The scales `Y` are unbounded as `X -> infinity`. At `omega' = omega`,
  - `omega = 10000/19219 = 0.5203184348... > 13/25 = 0.52`,
  - `tau = 14219/19219 = 0.7398407825... < 37/50 = 0.74`.
- **(b) Sharpened lag range.** Restricting centers to good windows of
  radius `ceil(K n)` (`K >= 2`, `n = ceil(log_3(8 Y))`) as in
  [[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504]],
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
  (`kappa = 133/10`) and `L13504` clause (a)
  (`d_8 = 354/(360 alpha) = 0.6204142576...`) confine the common lag at
  `omega' = omega` to
  `Y^(omega/(2 kappa) - o(1)) <= h <= Y^(d_8 omega + o(1))`, with
  - `omega/(2 kappa) = 50000/2556127 = 0.0195608434...`,
  - `d_8 omega = 0.3228129755...`.

The complete proof is on [the proof page](_proof.md).

## What it says

Plugging
[[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632]]'s
unconditional occupation exponent `beta = 9219/10000` into `L13617` clause
(a) strictly sharpens every exponent of `L13617` clause (b) (which used
`L13583`'s `beta = 9273/10000`), crossing the clean rational benchmarks
`omega > 13/25` (from `0.5188605821...` to `0.5203184348...`) and
`tau < 37/50` (from `0.7405697089...` to `0.7398407825...`) while raising
the `L328` Rhin lag floor from `0.0195060369...` to `0.0195608434...`.

## What it does not give

- **Does not exclude eightfold witnesses.** At scale `Y`, the return gap
  still covers `Y^(tau + o(1))` integers with `tau = 0.7398407825... > 1/2`.
- **Not effective.** Inherits the non-effective occupation constant from
  `L13632` (`L13533`) and the Subspace-theorem dependence of `L13504` in
  the upper lag bound of clause (b).

## Standing

Proved, tier 0: author-recorded by Plasma AI. No tier-granting review
record is filed under the verification contract, and no Lean declaration
covers this claim.

**Dependency roles.**

- [[theory/g2_divergence/L13617_parametric_fixed_lag_return/_index|L13617 (tier 0)]]
  supplies the parametric fixed-lag return theorem (clause (a)) and the
  good-window lag-range deduction (clause (b)).
- [[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632 (tier 0)]]
  supplies the unconditional occupation bound `A(V) <= C V^(9219/10000)`.
- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]]
  supplies Rhin's effective measure (`kappa = 133/10`).
- [[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504 (tier 1)]]
  clause (a) supplies the width-8 good-window endpoint count `Y^(d_8 + o(1))`.

## How to verify

Read [the proof page](_proof.md), then run the verification driver from
the repository root:

```sh
uv run --no-sync python \
    wiki/theory/g2_divergence/L13635_spectral_fixed_lag_return_9219/evidence/main.py
```

Both default and `--quick` runs finish in under one second.

## Roadmap

- [ ] Independent fresh-context verification record (tier 1)
- [ ] Bound fixed-lag return counts `Q(Y, h, s, eps)` below `Y^(1/2 - eta)`
  at `tau = 14219/19219`
