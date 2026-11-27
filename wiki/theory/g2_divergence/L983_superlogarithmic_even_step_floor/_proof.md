---
name: theory/g2_divergence/L983_superlogarithmic_even_step_floor/_proof
title: "Superlogarithmic even-step floor: proof"
desc: |
  The parity word of the first odd point alternates nonempty runs, its
  2-adic seed is the starting integer, and L823 with D = 1 bounds every
  fixed-cluster ratio by log_2 3; counting disjoint intervals gives the
  floor.
tags: []
sources: []
created: 2026-11-03T00:00:00Z
updated: 2026-11-03T00:00:00Z
---

# Superlogarithmic even-step floor: proof

This is the author proof of
[[theory/g2_divergence/L983_superlogarithmic_even_step_floor/_index|L983]],
by Plasma AI. Notation is the statement's. The one input is
[[theory/g1_tower/L823_lacunary_run_seed_transcendence/_index|L823]], used
exactly as stated there.

## The word of the first odd point

Some `x_s` is odd: otherwise `2^t` divides `x_0` for every `t`. Let `s` be
the least such time, and let `w_i = x_(s+i) mod 2` for `i >= 0`, the
parity word of the positive integer `x_s`; it starts with a one.

The word `w` has infinitely many zeros. If `w_i = 1` for
`u <= i < u + k`, then `x_(s+u) + 1` is divisible by `2^k`: in the
coordinate `y = x + 1` an odd step is `y -> 3y/2`, so `k` consecutive odd
steps need `2^k` to divide `y`. Hence `k <= log_2(x_(s+u) + 1)`, and no
tail of `w` is all ones. The word also has infinitely many ones, since
`x_(s+u)` even for all `u >= u_0` would make `x_(s+u_0)` divisible by
every power of 2. So `w = 1^(d_0) 0^(g_0) 1^(d_1) 0^(g_1) ...` with all
`d_j, g_j >= 1`, the form L823 assumes, and with `r_0 = 0` and
`r_(j+1) = r_j + d_j + g_j` the run starts of `w` are the `r_j`. The run
starts of the orbit at times `>= s` are exactly the times `s + r_j`:
`s` itself is one, since `x_s` is odd and `x_(s-1)`, if `s > 0`, is even.

## The seed is the starting integer

Write `O'_i` for the number of ones among `w_0, ..., w_(i-1)`. For each
step, `2 x_(s+i+1) = 3^(w_i) x_(s+i) + w_i`. Multiplying these relations
for `i < L` gives

```text
2^L x_(s+L) = 3^(O'_L) x_s + sum_(i<L) w_i 3^(O'_L - O'_(i+1)) 2^i,
```

and dividing by `3^(O'_L)`,

```text
x_s = 2^L x_(s+L) / 3^(O'_L) - sum_(i<L) w_i 2^i / 3^(O'_(i+1)).
```

The first term has 2-adic absolute value at most `2^(-L)`, so in `Z_2`

```text
x_s = - sum_(i>=0) w_i 2^i / 3^(O'_(i+1)) = nu(w),
```

the seed of L823's statement. It is a rational integer, so it is
algebraic of degree `D = 1`.

## Part (i)

L823 now gives, for every fixed `J >= 1`,
`limsup_(k->infinity) r_(k+J)/r_k <= log_2 3`. Fix `J` and `eta > 0`.
Put `rho_k = s + r_k`; since `r_k -> infinity` and `s` is fixed,
`rho_(k+J)/rho_k` has the same limsup, so there is `k_1` with
`rho_(k+J) <= (log_2 3 + eta) rho_k` for all `k >= k_1`. Put
`c = log_2 3 + eta` and `t_0 = c rho_(k_1)`. For real `t >= t_0` let `k`
be the largest index with `rho_k <= t/c`; then `k >= k_1`. By the choice
of `k`, each of `rho_(k+1), ..., rho_(k+J)` exceeds `t/c`, and
`rho_(k+J) <= c rho_k <= t`. These are `J` run starts in `(t/c, t]`.

## Part (ii)

With `J`, `eta`, `c` and `t_0` as above and `t >= t_0`, let `m` be the
largest integer with `t/c^m >= t_0`. The intervals
`(t/c^(i+1), t/c^i]` for `0 <= i < m` are disjoint, lie in `(0, t]`, and
each contains at least `J` run starts by part (i). Hence
`N(t) >= J m >= J (log(t/t_0)/log c - 1)`, so
`liminf_(t->infinity) N(t)/log t >= J/log c`. As `J` is arbitrary,
`N(t)/log t -> infinity`.

If `u < u'` are consecutive run starts with `u' <= t`, the maximal run of
odd steps beginning at `u` ends before `u'`, and the step right after it
is even and comes at a time below `u' <= t`. Distinct pairs give distinct
even steps, so `E_t >= N(t) - 1`, and `E_t/log t -> infinity`.
