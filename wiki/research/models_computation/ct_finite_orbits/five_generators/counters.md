---
name: research/models_computation/ct_finite_orbits/five_generators/counters
title: Signed counters and even carries in the five-swap construction
desc: |
  Even carries force the first successful divisibility test. Terminal
  labels bound entire components even when the projection merges
  disconnected or infinite sets of signed representatives.
tags: []
sources: []
created: 2026-12-16T17:05:37Z
updated: 2026-12-16T17:05:37Z
---

# Signed counters and even carries in the five-swap construction

***

Part of the [[research/models_computation/ct_finite_orbits/five_generators/_index|five-generator proof]].

Use odd $d\ge3$, $T=4U\ge4$, and $J\ge1$. Define
$$
 b=(d-1)/2,\qquad r_j=(T^j-1)/(T-1),\qquad r=r_J,\qquad u=T^J .
$$
The arithmetic rule starts at $n>0$, takes the first $1\le j\le J$
for which $d\mid r_jn$, and replaces $n$ by $T^jn+r_jn/d$.
It stops if all tests fail.

## Logical moves

The coordinates $X,Y,Z$ are nonnegative integers. Use signed
integers $K,Q$ and define
$$
 V=K-bX,\quad W=V+dQ,\quad N=2U X+2Y+Z,\qquad
 P=2d-1+(d-1)X+(d-1)Z-V+\pi,\quad L=rN-uW+\sigma .
$$
The offsets $\pi,\sigma$ are fixed real numbers throughout a
component. There is no independent test on V. Whenever the raw valuation
coordinates change by integers, taking floors preserves those increments.
For instance if the recovered K coordinate has a nonintegral offset,
use its floor as K and absorb the constant fractional difference into
$\pi,\sigma$. The valuation construction uses integer offsets.

The following table specifies sufficient source tests for soundness.
Every edge is undirected, and both endpoints must have $X,Y,Z\ge0$.

| Name | Source tests | ΔX | ΔY | ΔZ | ΔV | ΔQ |
|---|---|---:|---:|---:|---:|---:|
| A | $Z=0$ | −1 | $U$ | 0 | 0 | 0 |
| B | $X=0,\ Q,K,P,L\ge0$ | 0 | −1 | 2 | 0 | 0 |
| C | $Y=Q=0$ | 2 | 0 | −1 | 1 | 0 |
| H | $K\ge1,\ P\ge0$ | 0 | 0 | 0 | $d$ | −1 |
| G | $X=Z=K=0,\ P=2d-1,\ L\ge0,\ Q\ge2$ | 0 | 1 | 0 | 0 | −2 |

In addition there is a finite marker with the following property.

* Each endpoint of any A, B, C or G move has marker $-1$
  modulo 37. Each H multiplies the marker by $-1$.

A passage joining the endpoints of several consecutive C moves can
be subdivided freely for this argument. Assign marker $-1$ to the
added intermediate vertices. This preserves the table by linearity
and the absence of K, P and L tests on C. The actual numeric marker
need be $-1$ only at the two ends of the passage.
The tests $K,P\ge0$ on B are needed only at $Z=0$. A fixed lower
bound on L at B and G can be absorbed into $\sigma$. No test is
imposed on the sign of Q on any H edge.

**Claim.** If the arithmetic rule halts from all positive inputs,
every component of this graph is finite. Extra restrictions, missing
vertices and missing edges do not affect this implication.

## Components with no C or no G

The following observations do not use the marker. Once N and W are
bounded in absolute value on a component, all five coordinates are bounded.
Indeed $K\ge1,\ P\ge-d$ at both ends of every H edge, bounding V below
and above there. At G, $V=0$ at both ends. Hence $Q=(W-V)/d$
is bounded at all H and G endpoints, and it is unchanged elsewhere.
If the component contains neither move Q is constant. Finally
$V=W-dQ$ is bounded too.

With no C the quantity $W+dN$ is constant. If G occurs then $W\ge0$
at both ends of each G edge, giving an upper bound on N there.
Elsewhere N stays constant. Thus N and W are bounded. This argument
also allows arbitrary Q parity.

With no G the quantity $S=N-(T-1)W$ is constant. At every B edge
$$
                  L=rS-W+\sigma\ge0 .
$$
Hence W and N are bounded above at B. On every segment without B,
$2U X+2Y+TZ$ stays constant under A, C and H. It lies between
N and $TN$, bounding N throughout the component by comparison with
a B endpoint, or by its initial value if there is no B. The equation
for S now bounds W. In particular this handles every sector with
$\pi\ne0$, since G forces $V=0,\ \pi=0$.

## Even markers and premature transfers

Consider a component containing both C and G, so $\pi=0$.
The product of the marker and $(-1)^Q$ is invariant and equals
$-1$ by the C test. Thus all A, B, C and G endpoints have **even**
Q. Intermediate H vertices of odd Q are allowed.

Remove every vertex with
$$
                       X=V=0,\quad Q>0,\quad Z>0 .
$$
Here $K=0$, so neither direction of H can act. By the tests
the only possible incident edges are B. At fixed Q and $2Y+Z$
the removed vertices form finite paths, each with at most one
attachment to the rest at $Z=0$. Restoring them to finite components
preserves finiteness by finite degree. In particular when Z is odd
there is no such attachment.

Project the remaining graph to $(X,Y,Z,W)$, forgetting the H moves.
Allow coincident images to merge even when the original fibers are
disconnected. Every other row has one prescribed increment in the
four coordinates. Orient the images as in the table. A, B and C
cannot compete by the zero tests and positive donors. At a G source
we have $X=Z=0$, and $W$ is a positive multiple of $2d$.
In fact on *any* projected label with these properties a B source
would require
$$
      0\le V\le2d-1,\qquad W=V+dQ,\qquad Q\text{ even}.
$$
This forces $V=0,\ Q>0$, so its B target was removed. Thus the
projection is the graph of a partial function. No lifting through
merged fibers is required for soundness.

## Every infinite trajectory eventually runs the program

An infinite forward trajectory must use G infinitely often. On a
tail without G, the same invariant S and bound at B as above give
bounded N and W even in the projected graph. A directed cycle there
cannot contain C since it increases N by $T-1$. Without C, each
A or B strictly decreases $(U+1)X+Y$.

In an infinite continuation, each G block must exhaust $W/(2d)$,
since no other row can proceed before exhaustion. When $W=0$
only a full B transfer can continue. This reaches a starting label
$(0,0,n,0)$ where $n=2Y_{\rm before\ B}>0$ is even. These
successive starting sizes grow without bound as N never decreases
and each G increases it by two.

From a start $n$, C is forced until Z vanishes and A until X
vanishes. The test after trial j has
$$
          (X,Y,Z,W)=(0,T^j n/2,0,r_jn).
$$
Since n is even and d is odd, $d\mid W$ is equivalent to $2d\mid W$.
When the test fails only B can proceed, transferring all Y to Z
before another trial. When the test succeeds only G can proceed.
Its full block adds $r_jn/(2d)$ to Y. Then B gives precisely the
new start $T^jn+r_jn/d$. At the test after trial $J+1$
$$
               L=(r T^{J+1}-u r_{J+1})n+\sigma=\sigma-u n .
$$
Neither outgoing move is available there for sufficiently large n.
Thus an infinite trajectory supplies an infinite arithmetic run on
a tail.

## Uniform halting

If all projected trajectories stop, each weak component has a single
terminal vertex. Its value $N_*$ bounds N throughout. Each path to
that terminal vertex contains at most $N_* /(T-1)$ C steps and
$N_* /2$ G steps. Consequently
$$
               W_*-N_* /(T-1)\le W\le W_*+dN_* .
$$
The initial observation about H and G now bounds Q and V on each
original component. This handles the possibility that a given
projected label has infinitely many signed representatives.
All components are finite.

## Genuine trajectories

Assume $3\nmid d$. Multiply an infinite arithmetic input by a
sufficiently large multiple of six coprime to d. This preserves the
successful indices and scales every update by that same factor.
All starts are then divisible by six and may be assumed greater
than $2d$.

Set both offsets to zero. Take $Z=n,\ X=Y=V=Q=0$ and marker
$-1$. In a trial run C with $V=W,\ Q=0$. At entry $W\le Z$,
since $r_j\le T^j$. The C increment on K is $d$, and on P
it is $d-2$. The whole C block has length divisible by three.
At its end use reverse H to reduce V to the interval $[0,2d-1]$
using an even number of H steps. The number is $2\lfloor W/(2d)\rfloor$, at least two.
Each smaller representative has $K\ge bX\ge1$, and $P\ge d$
because the larger representative had $P\ge0$.

Apply A to exhaustion. Here $K\ge bX,\ P\ge (d-1)X$ throughout,
since V is normalized. On failure $V>0$, use B to transfer Y to Z
and then H to restore $V=W,\ Q=0$. The smallest representative
has $K\ge V\ge1$, and $W\le Z$ gives sufficient P for every
step. On success $V=0$ and Q is positive and even. G exhausts Q,
and B transfers Y to Z. All H blocks have even length, as required.

The energy L decreases by one at C, stays constant on A, B and H,
and increases by $2r+2du$ at G. Its value after trial j's C block
is $(r-r_j)n\ge0$ for $j\le J$, so all intended tests pass.
Every infinite arithmetic run therefore gives unboundedly many
logical points.
