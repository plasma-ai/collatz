---
name: theory/g2_divergence/L982_growth_exponent_odd_density
desc: |
  L982 (growth exponent and odd density): on every positive shortcut
  orbit the growth exponent gamma = limsup (log x_t)/t and the upper odd
  density delta-bar satisfy delta-bar log 3 - log 2 <= gamma <=
  delta-bar log(3/2). Hence gamma = log(3/2) exactly when delta-bar = 1,
  an explicit ceiling on either is an explicit ceiling on the other, and
  delta-bar > log_3 2 forces divergence. Elementary; proved; map: T.
tags: []
sources: []
id: L982
statement: |
  Map convention T(n) = n/2 for even n and T(n) = (3n+1)/2 for odd n,
  on the positive integers. Let x_0 >= 1, x_t = T^t(x_0), let
  O_t = #{s < t : x_s odd} be the number of odd steps before time t,
  let delta-bar = limsup_(t->infinity) O_t/t be the upper odd density,
  and let gamma = limsup_(t->infinity) (log x_t)/t be the growth
  exponent, with natural logarithms (log x_t >= 0 since x_t >= 1).
  (i) For every t >= 0: 3^(O_t) (x_0 + 1) <= 2^t (x_t + 1) and
  2^(O_t) (x_t + 1) <= 3^(O_t) (x_0 + 1).
  (ii) delta-bar log 3 - log 2 <= gamma <= delta-bar log(3/2).
  (iii) gamma = log(3/2) if and only if delta-bar = 1. For every real
  delta > 0: if delta-bar <= 1 - delta/log(3/2) then
  gamma <= log(3/2) - delta, and if gamma <= log(3/2) - delta then
  delta-bar <= 1 - delta/log 3.
  (iv) If delta-bar > log_3 2, in particular if delta-bar = 1, then the
  values x_t are pairwise distinct and x_t -> infinity. [map: T]
status: proved
tier: 0
depends_on: []
created: 2026-11-03T00:00:00Z
updated: 2026-11-03T19:56:55Z
---

# theory/g2_divergence/L982_growth_exponent_odd_density

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L982_growth_exponent_odd_density/_proof|_proof]]: In the coordinate y = x + 1 an odd step multiplies by 3/2 and an even
step lies between halving and the identity; the two-sided bound,
limits along density-attaining times and the bounded-or-divergent
dichotomy give all four parts.

[[theory/g2_divergence/L982_growth_exponent_odd_density/evidence/_index|evidence/]]: Exact finite checks of L982(i): both comparison inequalities for every
start below 2^14 over 300 steps, their equality cases, and two mutations
that must fail. Parts (ii)-(iv) rest on the proof.

***

## Significance

This card is the exact dictionary between the two forms of the growth
ceiling problem: a ceiling on how fast a positive orbit can grow, and a
ceiling on how often it can take odd steps. The trivial ceiling
`x_t + 1 <= (3/2)^t (x_0 + 1)` is part (i) with `O_t <= t`;
[[theory/wall/foundations/L31_divergent_boundary_conditions/_index|L31(iii)(c)]]
records the corresponding exponent bound in charter time, `(1/2) log(3/2)`
per step of the ordinary map for a divergent orbit. Part (ii) shows that
the growth exponent
`log(3/2)` is attained exactly by orbits whose odd steps have upper
density one, so the open target
[[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984]] (no
positive orbit has upper odd density one) is the statement that no
positive orbit attains the trivial ceiling's exponent. Part (iii) converts
any explicit density ceiling `1 - delta'` into the explicit growth ceiling
`log(3/2) - delta' log(3/2)`, and any explicit growth ceiling
`log(3/2) - delta` into the density ceiling `1 - delta/log 3`.

Part (iv) places every orbit with upper odd density above `log_3 2` among
the divergent orbits of
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]], so the
density-one orbits of L984 are the fastest conceivable divergent orbits.
[[theory/g2_divergence/L983_superlogarithmic_even_step_floor/_index|L983]]
gives the strongest unconditional lower bound on the even steps the corpus
supports, `E_t / log t -> infinity` with `E_t = t - O_t`; the target asks
for `E_t >= delta' t`.

## Proof

The proof is in [_proof.md](_proof.md). It uses the coordinate
`y_t = x_t + 1`, in which an odd step multiplies by `3/2` exactly and an
even step sends `y` to `(y + 1)/2`, between `y/2` and `y`. No corpus claim
is consumed; part (iv) reproves the bounded-or-divergent dichotomy for the
case it needs.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L982_growth_exponent_odd_density/evidence/main.py
```

The driver checks both inequalities of part (i) on every start below
`2^14` for the first 300 steps with exact integers, and their equality
cases: each is an equality exactly while every step so far has been odd,
as for `x_0 = 2^k - 1` through time `k`. Two mutations must fail:
`2^(O_t)` in place of `2^t` in the first inequality, and `2^t` in place
of `2^(O_t)` in the second; each breaks at the first even step of every
start. Parts (ii)-(iv) are limit statements and rest on the proof.

## Current standing

Proved, tier 0: author-recorded by Plasma AI. No independent review or
formalization is asserted.

## Roadmap

- [x] Exact two-sided comparison of growth exponent and upper odd density
- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] The open direction is L984 itself; its research page,
      [[research/g2_divergence/growth_ceiling_l984/_index|the growth-ceiling
      attack]], records the exclusions, the surviving words and the
      obstructions met.
