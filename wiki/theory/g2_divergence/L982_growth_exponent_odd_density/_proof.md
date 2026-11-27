---
name: theory/g2_divergence/L982_growth_exponent_odd_density/_proof
title: "Growth exponent and upper odd density: proof"
desc: |
  In the coordinate y = x + 1 an odd step multiplies by 3/2 and an even
  step lies between halving and the identity; the two-sided bound,
  limits along density-attaining times and the bounded-or-divergent
  dichotomy give all four parts.
tags: []
sources: []
created: 2026-11-03T00:00:00Z
updated: 2026-11-03T00:00:00Z
---

# Growth exponent and upper odd density: proof

This is the author proof of
[[theory/g2_divergence/L982_growth_exponent_odd_density/_index|L982]], by
Plasma AI. Notation is the statement's: `x_t = T^t(x_0)` with `x_0 >= 1`,
`O_t` the number of odd steps before time `t`, `delta-bar` the upper odd
density and `gamma` the growth exponent.

## The coordinate y = x + 1

Put `y_t = x_t + 1`. Every `x_t` is a positive integer, since `T` maps
positive integers to positive integers, so `y_t >= 2`. If `x_t` is odd,
`y_(t+1) = (3 x_t + 1)/2 + 1 = 3 y_t / 2`. If `x_t` is even,
`y_(t+1) = x_t/2 + 1 = (y_t + 1)/2`, and since `y_t >= 1`,

```text
y_t / 2 < (y_t + 1)/2 <= y_t,
```

with equality on the right only when `y_t = 1`, which never occurs.

## Part (i)

Both inequalities hold at `t = 0` with equality. An odd step multiplies
each side of `3^(O_t) y_0 <= 2^t y_t` by 3, since `2^(t+1) y_(t+1) =
3 * 2^t y_t` and `O_(t+1) = O_t + 1`. An even step leaves the left side
unchanged and replaces `2^t y_t` by `2^(t+1) y_(t+1) = 2^t (y_t + 1)`,
which is larger. Induction gives `3^(O_t) y_0 <= 2^t y_t`. In the same
way an odd step multiplies each side of `2^(O_t) y_t <= 3^(O_t) y_0` by 3,
and an even step replaces `y_t` by `y_(t+1) < y_t` and leaves the other
factors unchanged. So both inequalities hold for every `t`, each with
equality exactly while every step so far has been odd.

## Part (ii)

Since `x_t >= 1`, `log x_t <= log y_t <= log x_t + log 2`, so `gamma` is
also `limsup (log y_t)/t`. Taking logarithms in (i),

```text
(O_t/t) log 3 - log 2 + (log y_0)/t  <=  (log y_t)/t
                                     <=  (O_t/t) log(3/2) + (log y_0)/t.
```

The right inequality and `limsup (O_t/t) = delta-bar` give
`gamma <= delta-bar log(3/2)`, since `(log y_0)/t -> 0`. For the left one,
choose times `t_j -> infinity` with `O_(t_j)/t_j -> delta-bar`; along them
the left side tends to `delta-bar log 3 - log 2`, so
`gamma >= delta-bar log 3 - log 2`.

## Part (iii)

If `delta-bar = 1`, (ii) gives `gamma >= log 3 - log 2 = log(3/2)`, and
`gamma <= log(3/2)` because `delta-bar <= 1`. Conversely, if
`gamma = log(3/2)`, then `log(3/2) <= delta-bar log(3/2)` forces
`delta-bar >= 1`, so `delta-bar = 1`. For `delta > 0`: if
`delta-bar <= 1 - delta/log(3/2)`, the right inequality of (ii) gives
`gamma <= log(3/2) - delta`; if `gamma <= log(3/2) - delta`, the left one
gives `delta-bar log 3 <= log 3 - delta`, that is
`delta-bar <= 1 - delta/log 3`.

## Part (iv)

If `delta-bar > log_3 2`, then `delta-bar log 3 - log 2 > 0`, so by (ii)
`gamma > 0` and the orbit is unbounded. If `x_s = x_(s+p)` for some
`s >= 0` and `p >= 1`, then `x_(t+p) = x_t` for every `t >= s`, and the
orbit takes at most `s + p` values, so it is bounded. Hence the values of
an unbounded orbit are pairwise distinct. For every bound `V` only
finitely many positive integers are at most `V`, so only finitely many
times `t` have `x_t <= V`, and `x_t -> infinity`.
