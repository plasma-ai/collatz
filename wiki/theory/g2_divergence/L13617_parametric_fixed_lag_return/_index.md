---
name: theory/g2_divergence/L13617_parametric_fixed_lag_return
desc: |
  Parametric fixed-lag return theorem for any witness of eightfold
  square-root band residence on a divergent odd-Collatz orbit with
  occupation exponent beta in (0, 1), upgraded via L13583 (beta =
  9273/10000) to omega = 10000/19273 = 0.5188605821..., tau =
  14273/19273 = 0.7405697089..., Rhin lag floor omega/(2 kappa) =
  0.0195060369... via L328, and L13504 lag ceiling d_8 omega =
  0.3219085029... .
tags: []
sources: []
id: L13617
statement: |
  Let O(z) = (3z + 1) / 2^(e(z)) be the odd Collatz map on odd positive
  integers with e(z) = v_2(3z + 1), z_t = O^t(z_0), alpha = log_2 3,
  halving sum S(t, h) = sum_(i=0)^(h-1) e(z_(t+i)), and drift
  B(t, h) = sum_(i=0)^(h-1) log_2(1 + 1/(3 z_(t+i))). A witness of
  eightfold square-root band residence on a divergent orbit (z_t)
  consists of a constant c > 0, reals X -> infinity, band systems U of
  width 8 below X, and stretches z_(i_0), ..., z_(i_0 + N - 1) of
  N >= c sqrt(X) consecutive odd orbit values in [1, X] of which
  D_0 = o(N) lie outside U.
  (a) PARAMETRIC FIXED-LAG RETURN: suppose the divergent orbit (z_t)
  satisfies A(V) = #{t >= 0 : z_t <= V} <= C_0 V^beta for all V >= 1
  with fixed C_0 > 0 and beta in (0, 1). Put omega = 1/(1 + beta) and
  tau = 1 - omega/2 = (1 + 2 beta)/(2(1 + beta)). Then for every witness
  on (z_t) and every fixed omega' in (0, omega], at each X of the
  witness there exist a dyadic scale Y = 2^m in (X^(1/4)/2, X], integers
  h >= 1 and s, and at least N^(1 - o(1)) >= Y^(1/2 - o(1)) distinct odd
  values z in [Y, 2Y) of the stretch such that:
  (i) z and O^h(z) lie in the same half ([Y, sqrt(2) Y) or
  [sqrt(2) Y, 2Y)) of [Y, 2Y), and the halving sum of the h steps from z
  equals s;
  (ii) h <= N^(omega' + o(1)), |h alpha - s| <= N^(-omega' + o(1)),
  0 <= O^h(z) - (3^h / 2^s) z <= Y N^(-omega' + o(1)), and
  0 < |O^h(z) - z| <= Y N^(-omega' + o(1)) <= Y^(1 - omega'/2 + o(1)).
  Moreover the scales Y are unbounded as X -> infinity.
  (b) UNCONDITIONAL L13583 INSTANTIATION AND LAG RANGE: by L13583
  (beta = 9273/10000), every divergent orbit satisfies the hypothesis of
  (a) unconditionally, yielding
  omega = 10000/19273 = 0.5188605821... and
  tau = 14273/19273 = 0.7405697089... .
  With centers restricted to good windows of radius ceil(K n) (K >= 2,
  n = ceil(log_3(8Y))) as in L13504, Rhin's effective measure L328
  (kappa = 13.3) and L13504 clause (a) (d_8 = 354/(360 alpha) =
  0.6204142576...) confine the common lag at omega' = omega to
  Y^(omega/(2 kappa) - o(1)) <= h <= Y^(d_8 omega + o(1)), with
  omega/(2 kappa) = 0.0195060369... and d_8 omega = 0.3219085029... .
  Clause (a) is self-contained. Clause (b) uses L13583, L328, and L13504
  clause (a) (the upper lag bound inherits L13504's dependence on the
  published Subspace theorem; L13583 inherits L13533's non-effective
  Subspace threshold).
  [map: odd map O]
status: proved
tier: 0
depends_on: [L13583, L328, L13504]
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T13:20:25Z
---

# theory/g2_divergence/L13617_parametric_fixed_lag_return

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13617_parametric_fixed_lag_return/_proof|_proof]]: Proof of L13617: dyadic-shell drift tail bound from occupation exponent
beta, Markov filtering of uniform drift up to Dirichlet lag D = q_1 J,
color-and-residue pairing into N^(1 - o(1)) disjoint pairs at one lag
and halving sum, L13583 instantiation, and L328 / L13504 lag bounds.

[[theory/g2_divergence/L13617_parametric_fixed_lag_return/evidence/_index|evidence/]]: Certified 133-bit flint.arb verification of the exact L13583-sharpened
fixed-lag exponents omega = 10000/19273, tau = 14273/19273,
omega/(2 kappa), and d_8 omega against the L980 baseline.

***

**Every witness of eightfold square-root band residence on a divergent
odd-Collatz orbit produces at least `Y^(1/2 - o(1))` distinct values at
an unbounded sequence of dyadic scales `Y` that return within
`Y^(14273/19273 + o(1)) = Y^(0.7405697089... + o(1))` of themselves at
one common odd-step lag `h` and one common halving sum `s`.**

## Statement

Let `O(z) = (3z + 1)/2^(e(z))` on odd positive integers with
`e(z) = v_2(3z + 1)`, `z_t = O^t(z_0)`, `alpha = log_2 3`, halving sum
`S(t, h) = sum_(i=0)^(h-1) e(z_(t+i))`, and drift
`B(t, h) = sum_(i=0)^(h-1) log_2(1 + 1/(3 z_(t+i)))`. Let a witness of
eightfold square-root band residence on a divergent orbit `(z_t)` have
stretches of `N >= c sqrt(X)` values in `[1, X]` with `D_0 = o(N)`
outside the width-8 band system `U`.

- **(a) Parametric fixed-lag return.** If `(z_t)` obeys
  `A(V) = #{t >= 0 : z_t <= V} <= C_0 V^beta` for all `V >= 1`
  (`C_0 > 0`, `beta in (0, 1)`), put `omega = 1/(1 + beta)` and
  `tau = 1 - omega/2 = (1 + 2 beta)/(2(1 + beta))`. For every fixed
  `omega' in (0, omega]` and each `X` of the witness, there exist a
  dyadic scale `Y = 2^m in (X^(1/4)/2, X]`, integers `h >= 1` and `s`,
  and at least `N^(1 - o(1)) >= Y^(1/2 - o(1))` distinct odd values
  `z in [Y, 2Y)` of the stretch such that:
  1. `z` and `O^h(z)` lie in the same half (`[Y, sqrt(2) Y)` or
     `[sqrt(2) Y, 2Y)`) of `[Y, 2Y)`, with common halving sum `s`;
  2. `h <= N^(omega' + o(1))`, `|h alpha - s| <= N^(-omega' + o(1))`,
     `0 <= O^h(z) - (3^h/2^s) z <= Y N^(-omega' + o(1))`, and
     `0 < |O^h(z) - z| <= Y N^(-omega' + o(1)) <= Y^(1 - omega'/2 + o(1))`.
  The scales `Y` are unbounded as `X -> infinity`.
- **(b) Unconditional `L13583` instantiation and lag range.** By
  [[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583]]
  (`beta = 9273/10000`), every divergent orbit satisfies (a)
  unconditionally with
  - `omega = 10000/19273 = 0.5188605821...`,
  - `tau = 14273/19273 = 0.7405697089...`.
  Restricting centers to good windows of radius `ceil(K n)` (`K >= 2`,
  `n = ceil(log_3(8Y))`),
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
  (`kappa = 13.3`) and
  [[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504 clause (a)]]
  (`d_8 = 354/(360 alpha) = 0.6204142576...`) confine the common lag at
  `omega' = omega` to
  `Y^(omega/(2 kappa) - o(1)) <= h <= Y^(d_8 omega + o(1))`, where
  `omega/(2 kappa) = 0.0195060369...` and
  `d_8 omega = 0.3219085029...`.

The complete proof is on [the proof page](_proof.md).

## What it says

Clause (a) formalizes and independently verifies Report (a) of
[[research/g2_divergence/band_residence/fixed_lag|the fixed-lag research page]]
in general parametric form for any occupation exponent `beta in (0, 1)`.
Balancing the Dirichlet approximation error `N^(-omega)` against the
Markov-filtered drift tail `(D/N)^(1/beta) ~ N^(-(1 - omega)/beta)`
uniquely determines `omega = 1/(1 + beta)` and gap exponent
`tau = 1 - omega/2`. Plugging in `L13583`'s unconditional exponent
`beta = 9273/10000` (in place of `L980`'s `H_2(p_0) = 0.9499555271...`)
strictly improves `omega` from `0.5128322087...` to
`10000/19273 = 0.5188605821...`, lowers the return gap exponent `tau`
from `0.7435838956...` to `14273/19273 = 0.7405697089...`, and raises
the Rhin lag floor `omega/(2 kappa)` from `0.0192794063...` to
`0.0195060369...`. Any smaller `omega' in (0, omega]` remains valid if a
shorter lag upper bound is preferred.

## What it does not give

- **No exclusion of eightfold witnesses.** At scale `Y`, the return gap
  window holds `Y^(tau + o(1))` integers while the witness supplies
  `Y^(1/2 - o(1))` centers (`1/2 < 0.740569...`), so this theorem alone
  does not exclude divergent orbits or witnesses.
- **Non-effective threshold in clause (b).** Substituting `L13583` makes
  the occupation constant `C_0` non-effective; for an explicit constant
  valid at every `V >= 1`, apply clause (a) with
  [[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]]
  (`beta = H_2(1/alpha)`, `C_0 = 10`).

## What was on file and what is new

[[research/g2_divergence/band_residence/fixed_lag|Report (a) of `fixed_lag`]]
was previously unverified, stated only for `L980`'s `beta = H_2(p_0)`
(`omega = 0.5128322087...`, `tau = 0.7435838956...`,
`omega/(2 kappa) = 0.0192794...`), and lacked a tier-0 claim card. This
claim proves the full parametric statement for arbitrary `beta in (0, 1)`
and `omega' in (0, omega]` and sharpens every exponent unconditionally via
`L13583`.

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review is
filed under the verification contract, and no Lean declaration covers
the claim.

**Area frame.**
[[theory/g2_divergence/_index|The g2_divergence chapter frames band-residence witnesses and fixed-lag return structures on divergent orbits]].

**Dependency roles.**

- [[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583 (tier 0) supplies the unconditional occupation bound `A(V) <= C V^(9273/10000)` for divergent shortcut orbits]],
  instantiated in clause (b).
- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1) supplies Rhin's effective measure `|h alpha - s| >= c_R h^(-13.3)`]],
  giving the lower lag bound `Y^(omega/(2 kappa) - o(1))` in clause (b).
- [[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504 (tier 1), clause (a), supplies the width-8 good-window endpoint count `Y^(d_8 + o(1))`]],
  giving the upper lag bound `Y^(d_8 omega + o(1))` in clause (b)
  (inheriting its dependence on the published Subspace theorem).

**Comparison-only references.**
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]]
provides the effective baseline constants compared in the evidence
script; no proof step of clause (a) or (b) consumes `L980`.

## How to verify

Read [the proof page](_proof.md), then run the verification driver from
the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13617_parametric_fixed_lag_return/evidence/main.py
```

Both default and `--quick` runs finish in under one second and certify
all exact rational identities and 133-bit `flint.arb` enclosures for
`omega`, `tau`, `omega/(2 kappa)`, and `d_8 omega` under both `L13583`
and `L980`.

## Roadmap

- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] Bound fixed-lag return counts `Q(Y, h, s, eps)` below `Y^(1/2 - eta)`
      at `tau = 14273/19273` to rule out eightfold witnesses
