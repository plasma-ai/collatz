---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/alpha_survivor_cylinder_floor/evidence/cylinder_certificate
title: Exact surviving-cylinder floor for the L620 perpetuity
desc: |
  The self-contained derivation of the surviving-cylinder floor for
  the L620 perpetuity: the g = 5, delta = 1, h = 2 cylinder's exact
  alpha_n and Haar cost giving sigma_n >= (1/16) 8^(-n), the periodic
  strengthening with its 2^(n+H) < 3^H criterion, and the scope notes
  (a survival floor, not an exclusion; twin-compatible; silent on
  MCLD's conductor divisibility). A tier-0 experiment derivation, not
  a filed claim.
tags: []
sources: []
created: 2026-08-01T01:47:30Z
updated: 2026-08-01T01:47:30Z
---

# Exact surviving-cylinder floor for the L620 perpetuity

***

This is a tier-0 experiment derivation, not a filed claim.

Under L620(C), take the cylinder

- `g=5`;
- `delta_i=1` for every crossing `i`;
- `h_i=2` between consecutive crossings.

Then `D_{i-1}=i-1` and `E_i=6+2(i-1)`, so

`alpha_n = sum_{i=1}^n 2^(i-1)(2^1-1)(2/3)^(6+2(i-1))`

`= (2/3)^6 sum_{i=0}^{n-1}(8/9)^i`

`= (64/81)(1-(8/9)^n) < 64/81 < 1`.

Every phase in this cylinder therefore survives the depth-`n` L620 test.  Its
Haar probability is

`2^-6 * (2^-1)^n * (2^-2)^(n-1) = 2^(-3n-4) = (1/16)8^-n`.

Consequently `sigma_n >= (1/16)8^-n` for every `n`.  In particular no bound
`sigma_n <= C theta^n` with fixed `C` and `theta<1/8` is possible.  Since the
survey's census criterion asks for a per-crossing factor below `1/9`, this
cylinder alone prevents the alpha-survival mechanism from meeting that bar:
over one crossing its `h=2` band advance multiplies the first-order census by
`3^2=9` while the cylinder costs only `1/8`, leaving the exact net multiplier
`9/8>1` (the initial `1/16` is constant).  This says nothing against MCLD's
additional conductor divisibility; it closes only the question of whether the
L620 perpetuity filter itself might asymptotically beat its measured pricing.

The `3n-1` twin obeys the same phase law, so the cylinder is a survival floor,
not an exclusion, and has the required twin behavior.

## Periodic strengthening

More generally, set every `delta_i=1` and take a periodic positive-integer
sequence of `h` values with period length `n` and sum `H`.  Its one-period
multiplier is

`P = 2^n (2/3)^H = 2^(n+H)/3^H`.

Whenever `P<1`, the sum of all carry terms is finite; increasing the fixed
initial `g` makes it at most one.  That initial choice costs only a constant.
The cylinder's asymptotic probability cost per period is `2^-(n+H)`, while
the band census grows by `3^H`.  But `P<1` is exactly
`3^H/2^(n+H)>1`: **every such contractive periodic survivor cylinder has
net census multiplier greater than one.**

An explicit sharp small period is `(n,H)=(7,12)`, with
`h=(2,2,2,2,2,1,1)`.  Here `P=2^19/3^12<1`; `periodic_cylinder.py` computes
the exact initial buffer and verifies that the probability cost `2^-19` is
outgrown by the band factor `3^12`.  Rational choices `H/n` decreasing to
`log_(3/2) 2` give probability exponents `(n+H)/n` decreasing to
`log_(3/2) 3`, matching the first-order census exponent rather than beating
it.  Thus conditioning on survival also invalidates use of the unconditional
mean `E[h]=2` as a universal crossings-per-band conversion; the explicit
constant `(1,2)` cylinder already suffices for the survey's `1/9` bar, while
the periodic family explains the exact critical geometry.
