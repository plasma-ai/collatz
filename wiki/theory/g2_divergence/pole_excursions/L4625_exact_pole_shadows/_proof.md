---
name: theory/g2_divergence/pole_excursions/L4625_exact_pole_shadows/_proof
title: "Exact pole shadows and a sufficient full-envelope test \u2014 argument"
desc: "Exact pole shadows and a sufficient full-envelope test."
tags: []
sources: []
created: "2026-10-27T10:50:00Z"
updated: 2026-10-27T11:06:55Z
---

# Exact pole shadows and a sufficient full-envelope test — argument

Write $T_e(x)=(3^e x+e)/2$, for $e\in\{0,1\}$. On a rational
of odd denominator use the parity of its numerator. Put
$d(x)=v_2(x+1)$ and
$D_x(t)=\max_{s\ge0}(3d(x_{t+s})-2s)$, allowing infinity.
A pole equal to $-1$ has infinite own depth.

## Exact common prefix

If two odd-denominator rationals have the same parity, one common step
multiplies their difference by $3^e/2$. Its binary valuation drops by one.
If the initial valuation is $\lambda\ge0$, the first $\lambda$ bits agree
and the next bits differ. This proves the exact prefix assertion, including
its endpoint. Since $y+1=a(x-c)$ and $y>0$, $x-c\ne0$; valuation gives
$d(y)=v_2(a)+\lambda$.

Suppose $D_x(t)\le W$. At input time $t+s+u$ the depth is at most
$B=\lfloor(W+2s+2u)/3\rfloor$. If the current pole has own depth greater
than $B$ after $u$ steps, a common prefix of length at least $u+B+1$
would force $B+1$ input odd steps there, a contradiction. Thus
$\lambda\le u+B$ and

$$
3d_y(t+s)-2s\le W+5u+3v_2(a_{t+s}).
$$

A uniform nonnegative upper bound $C$ for the last two terms, at every
future cut, gives $D_y(t)\le W+C$. The existence of these pole witnesses
is an additional hypothesis. An unsuccessful short witness search does
not disprove a small actual envelope.

## What a rational shadow does not prove

A reduced rational with denominator $3^j$, $j>0$, loses at least one
factor three at an odd step. A nonzero numerator cannot be halved
integrally forever, so such an odd step must occur. Repeating clears
the denominator in finite time. This argument says nothing about the
future of a positive integer landing, and does not classify negative
integer cycles.

A fixed rational $c=p/q\ne x$ satisfies
$\lambda\le\log_2|qx-p|$. The height of the pole belongs in that bound.
There is no corresponding bound in terms of $x$ alone for moving poles:
for $r\ge1$, choose $J$ so large that

$$
x=1,\quad y=2^r-1,\quad a=3^J/206,\quad
c=1-206\,2^r/3^J\in(0,1).
$$

Then $x,y$ are positive ordinary local values and $\lambda=r+1$ while
$x$ stays fixed. This is a local counterexample, without original-source
payment. It refutes only the height-free inference.

## Original histories, controls and scope

The evidence rebuilds the four guarded original histories of
[[theory/g2_divergence/pole_excursions/L4617_fixed_source_residual_guard/_index|L4617's complete residual equation]]
with parameters $32,64,128,256$. It verifies literal agreement and its
first failure, the full original ternary unit and complete convergent
futures. Their first output exits with $D\le12$ are at
$1087,1183,1375,1759$. These are finite facts about four unchanged pairs.
The finite pole census and its scope are in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/resonant_shadows/failure_boundaries|failure boundaries]].

The common-prefix calculation has counterparts for other odd multipliers
and signs; it is transport, not positive-source exclusion. Each ordinary
application fixes its original integers, rather than replacing them by
successive finite lifts. This proof supplies neither the future witnesses
in the sufficient test nor their occurrence on an arbitrary source.
