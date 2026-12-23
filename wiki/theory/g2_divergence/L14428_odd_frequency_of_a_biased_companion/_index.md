---
name: theory/g2_divergence/L14428_odd_frequency_of_a_biased_companion
desc: |
  With independent shortcut bits of odd probability 3/4, a
  prescribed affine companion almost surely merges at equal
  adjusted counts or has upper odd frequency below 5/8.
  Rational offsets of restricted height admit a uniform bound
  on finite prefixes. This gives no individual integer estimate.
tags: []
sources: []
id: L14428
statement: |
  Use T(2z)=z, T(2z+1)=3z+2 on the 2-adic integers. Let J_t
  count odd departures in the first t steps. Sample X by
  independent departure bits with odd probability 3/4. Prescribe
  j_0 in Z and E_0 in Z_2 before sampling, and set
  3^(j_0)(Y+1)=X+1+E_0. A merger at t>=0
  means T^t X=T^t Y and j_0+J_t(X)-J_t(Y)=0. Put
  r=507727416291/814408841860 < 623431/1000000 < 5/8 < log_3 2.
  Almost surely there is a merger or limsup J_n(Y)/n <= r.
  For every A,C,epsilon>0 and 0<rho<1, uniformly in prescribed
  |j_0|<=C ln n and E_0=u/v with u,v integers, v positive odd
  and log_2(1+|u|+v)<=n^(1-rho), the probability of no merger
  through date n and J_n(Y)>(r+epsilon)n is O(n^(-A)), with
  constant depending only on A,C,epsilon,rho. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T03:07:31Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14428_odd_frequency_of_a_biased_companion

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14428_odd_frequency_of_a_biased_companion/_proof|_proof]]: At mismatches the adjusted count follows a biased walk. A table
of three successive waits bounds the mean cost away from zero.
At zero, the random odd count in a long wait makes a second long
wait unlikely. A height bound then controls the total delay.

[[theory/g2_divergence/L14428_odd_frequency_of_a_biased_companion/evidence/_index|evidence/]]: Compute the maximum three-wait cost over all odd 12-bit
offsets at every level modulo 1024. Replay one maximizer
per level directly from the two shortcut bits.

***

**A prescribed companion of a path with independent bits of
odd probability $3/4$ almost surely merges at equal adjusted
counts or has an exponentially decreasing real multiplier.**

## Statement

Use $T(2z)=z$, $T(2z+1)=3z+2$ on $\mathbb Z_2$. Write
$J_t(z)$ for the number of odd states among $T^i z$ for
$0\le i<t$. Sample $X$ by giving its successive departure
bits independent values, each odd with probability $3/4$.
For $j_0\in\mathbb Z$ and $E_0\in\mathbb Z_2$ prescribed
before sampling, define $Y$ by
$$
 3^{j_0}(Y+1)=X+1+E_0.
$$
A merger at date $t\ge0$ means both $T^tX=T^tY$ and
$j_0+J_t(X)-J_t(Y)=0$. Put
$$
 r=\frac{507727416291}{814408841860}
 < \frac{623431}{10^6}<\frac58<\log_3 2 .
$$
Almost surely either there is a merger or
$$
 \limsup_{n\to\infty}\frac{J_n(Y)}n\le r.
$$

Fix $A,C,\varepsilon>0$ and $0<\rho<1$. Allow the prescribed
parameters to vary with $n$ subject to
$$
 |j_0|\le C\ln n,\qquad E_0=u/v,\qquad
 \log_2(1+|u|+v)\le n^{1-\rho}
$$
with $u,v$ integers and $v$ positive odd. Uniformly in these choices,
$$
 \Pr\big(\text{no merger at any }0\le t\le n,\
          J_n(Y)>(r+\varepsilon)n\big)
 =O_{A,C,\varepsilon,\rho}(n^{-A}).
$$

## What it says

On no merger, the real multiplier $3^{J_n(Y)}/2^n$ has
upper logarithmic rate at most $r\ln 3-\ln 2<0$ almost surely.
At mismatches the mean change of adjusted count is $1/2$.
The [proof](_proof.md) bounds the limiting upper average
number of agreements per mismatch strictly below three on
no merger, almost surely. This puts the lower mismatch
frequency above $1/4$, enough to bring the upper odd frequency
below $5/8$. The estimate includes returns to adjusted count zero.

For any prescribed list of at most $n^D$ eligible pairs on the
same input, apply the finite estimate with exponent $A+D$
and sum. This still costs $O(n^{-A})$ for fixed $D$.

## What it does not give

This bounds the joint event, with no conditioning on eventual
survival. The almost sure assertion holds for each prescribed
pair. It does not give a common exceptional set for all 2-adic
offsets or a bound at a specified positive integer.

The uniform estimate cannot extend to all rational heights.
Take $j_0=0$, $E_0=2^n$. The first $n$ bits agree and
$T^tY-T^tX=2^{n-t}3^{J_t(X)}\ne0$ through $n$. The companion
frequency then tends to $3/4$ in probability.

## What was on file and what is new

[[theory/g2_divergence/pole_excursions/L4601_bernoulli_affine_coalescence/_index|L4601]]
treats all rational affine maps simultaneously. For bias above
one half it gives shifted coalescence or divergence of the count
difference in one direction. Here the slope is restricted to
$3^{-j_0}$ and the bound gives a linear rate in shortcut time.
[[theory/g2_divergence/L9341_biased_pair_merger_bound/_index|L9341]]
bounds the probability of a meeting for the pair $X,(X-1)/2$ with
first bit fixed. [[theory/g2_divergence/L9394_bernoulli_gauge_seven_drift/_index|L9394]]
gives a linear mismatch rate for a different offset recursion,
with seven in place of one. The stopped biased inverse words in
[[theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_index|L14315]]
do not provide a bound for a second path with a prescribed offset.

**The search behind "new".** The search on 2026-12-23 covered
the ledger, theory and research pages and library cards for
Bernoulli affine maps, predictable thinning, biased companions,
biased mismatches, $507727416291$ and the scaled sum $9728785360960$.
No outside literature search was made.

## Standing

Proved at tier 0. The statement and calculation come from
working arguments on biased paths, including a comparison
of short words after long waits. Two separate readers (Astra),
distinct from the card author, examined the companion bound
and the finite estimate. No independence from the original
writers is assumed. The [proof](_proof.md) derives both bounds,
including the correction for omitted valuations and the control
of waits at zero. The finite recursion has been recomputed
with integers. No other claim is used as an input.

## How to verify

Check (1) on the four pairs of bits. In (4) count only the
uncompleted waits at the precision cutoff. In §5 check that
the length of a wait at zero is known before its bits and
that future conditioning is removed before iteration.

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14428_odd_frequency_of_a_biased_companion/evidence/main.py
~~~

The [[theory/g2_divergence/L14428_odd_frequency_of_a_biased_companion/evidence/_index|integer calculation]]
checks (3) and the rational constants. The probability bounds
require the argument on paper.

## Roadmap

The stated estimates are complete. Applying them after a
selection of companions from the observed bits would require
control of that selection, for example by covering every
choice with a prescribed polynomial list of eligible pairs.
