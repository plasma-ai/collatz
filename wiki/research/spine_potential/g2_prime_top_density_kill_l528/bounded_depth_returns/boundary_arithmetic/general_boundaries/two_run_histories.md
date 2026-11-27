---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/general_boundaries/two_run_histories
title: Two-run histories and a last-three realization family
desc: |
  Exact two-run coefficient formulas, failure of the fixed first run at lengths one and two, and a repaired last-depth-three family.
tags: []
sources: []
created: 2026-10-26T05:59:18Z
updated: 2026-10-26T05:59:18Z
---

# Two-run histories and a last-three realization family

***

Use the positive P5 conventions of
[[theory/g2_divergence/L4100_good_root_boundary_reduction/_index|L4100]].
For n,m>=1, a boundary with greedy word `3^n 2^m` has

```text
c = -36*27^(-n) mod (11*8^m), as the least residue,
rho=(16^n c-8)/11,
z=9^m(27^n c+36)/(11*8^m)-4.
```

A boundary with word `2^m 3^n` instead has

```text
q = -36*16^(-n) mod (11*9^m), as the least residue,
z=(27^n q-8)/11,
rho=8^m(16^n q+36)/(11*9^m)-4.
```

These formulas come from composing
`f_2^m(y)=(9/8)^m(y+4)-4` and
`f_3^n(y)=(27/16)^n(y+8/11)-8/11`.
Integrality gives the displayed residue conditions. The boundary bound
`0<z<3^(3n+2m)` selects the least positive representative in the first
formula and `0<z<3^(2m+3n)` does so in the second. The candidate still
needs the literal greedy root, D, and boundary tests. These formulas
alone are not an assertion that every parameter is a boundary.

## An exact failure at fixed m

The second formula with fixed m=1 gives only q in
`{18,54,63,72,90}`; no endpoint is in D. For fixed m=2 the only
q-classes reaching D are q=288 and q=612. The former gives
`z=8 mod 64`, so the next depth is one. The latter gives
`z=12 or 20 mod 32`, so the next depth is one or zero.
All these endpoints therefore have future zero. Varying n inside
these fixed q-classes cannot realize arbitrary fixed futures.
The residue periods and next depths are checked completely by the
[[theory/g2_divergence/L4101_finite_history_boundary_lifting/evidence/_index|last-three evidence]].

## Varying the first run repairs finite realization

Put

```text
W_a=(3^(2a+4)-25)/4,
rho_a=12*8^a-4,
past word=2^a 3,  P=2a+3,  Q=3^P.
```

Intermediate anchors are `12*9^i*8^(a-i)-4`; they have depth two
for i<a and depth three at i=a. Since
`v_3(2rho_a-1)=1`, rho_a is inverse-free and good. The whole
history is greedy by L4100. The known boundary 14756 is W_3.

For a large parameter with fractional part of `log_2 Q` in an
interior subinterval of `(0,log_2(4/3))`, the endpoint has
`s=0,kappa=0`. Both band decrements occur on open intervals:
`(1/32,1/8)` suffices for delta=1 and `(1/4,3/8)` for delta=0.
Indeed W_a/Q tends to 3/4 and its predecessor divided by Q tends
to 4/9, so the endpoint and predecessor bands follow with strict
margins. The threshold at both endpoints is P.

For a prescribed residue r divisible by four modulo 2^M,

```text
9^a=(4r+25)/81 mod 2^(M+2)
```

has one exponent class modulo `2^(M-1)`, since powers of nine
exhaust the units one modulo eight. Along that progression the
fractional parts of `(2a+3)log_2 3` are dense. Thus arbitrarily
large a realize each legal finite future, either terminal depth,
and either band decrement, in the four classes
`(0,3,0,delta,e)`. The 124 bounded constructions use rational
logarithm intervals to certify the actual bands.

This repair realizes finite futures; it does not exclude a future
of length b(W_a)+1. The more general
[[theory/g2_divergence/L4101_finite_history_boundary_lifting/_index|simultaneous construction]]
allows arbitrary initial past words and all 26 classes.
