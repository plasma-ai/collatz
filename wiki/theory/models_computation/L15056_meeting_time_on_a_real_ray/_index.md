---
name: theory/models_computation/L15056_meeting_time_on_a_real_ray
desc: |
  For starts in ratio 3^h on an interval of length 2^s,
  the probability of distinct images at s is of order
  min(1,h/sqrt(s)). This uses fresh lower parities.
tags: []
sources: []
id: L15056
statement: |
  Let [x] denote a nearest integer with ties down and put
  F(x)=3^([x] mod 2) x/2 for x>0. If y is uniform on any
  positive interval of length 2^s, s,h positive integers,
  the probability that F^s(y) differs from F^s(3^h y) lies
  between absolute positive constants times min(1,h/sqrt(s)).
  This holds even conditionally on y-[y] almost surely.
  [map: nearest integer real map F]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T22:55:16Z
updated: 2026-12-24T22:55:16Z
---

# theory/models_computation/L15056_meeting_time_on_a_real_ray

[[theory/models_computation/_index|..]]

[[theory/models_computation/L15056_meeting_time_on_a_real_ray/_proof|_proof]]: In the walk continued with fair bits the mean wait
at d is at most 7+2v_2(d). Sum using expected visits.

***

**The transition in the meeting probability is at $s$ of order $h^2$.**

## Statement

Write $[x]$ for the nearest integer, ties down. Put
$F(x)=3^{[x]\bmod 2}x/2$ on the positive reals.
Fix integers $h,s\ge1$. If $y$ is uniform on any interval
of length $2^s$ there, then
$$
 \Pr(F^s(y)\ne F^s(3^h y)\mid y-[y])
               \asymp\min(1,h/\sqrt{s})
$$
almost surely. Both constants are absolute.

## What it says

In the walk continued with fresh fair bits after $s$
each change of gap is fair. The mean wait in this walk can
be bounded in terms of the exponent of two dividing
the current gap. Those costs have bounded average over
each initial interval of gaps.

## What it does not give

The sampling interval grows with $s$. This is not an
estimate for integer starts under the shortcut map. For
$s=h=1$, $0<y<1/6$ gives two starts halving forever,
so the actual mean waiting time can be infinite.

## What was on file and what is new

The primitive pair process in L1000 has a different state
space and transition rule. A search for the real map,
nearest integer errors and meetings on ternary rays found
no such tail estimate in the theory pages. The real
graph argument needs only convergence at $h=1$.

## Standing

The parity conditioning refines the equal width computation
in [[../library/vasilyev_2026_real_steps/corollary_3_2|Vasilyev's Corollary 3.2]].
We derive it and the two bounds directly.

## How to verify

Read `real_pair` in `paper/parts/p02_two_starts/pair_law.tex`.
For $d=1$ the two valuations are one and two. At this
level with $n=0$ the odd step leaves valuation at most one.

## Roadmap

For counting paths in the real graph the lower point can
have a density bounded by a multiple of the uniform one
on a union of intervals of this length.
