---
name: research/models_computation/annular_gluing/annular_geometry
title: "Exact port geometry and return tests"
desc: "Naive gluing, fixed-label payment, and first-return order fail at explicit integer witnesses."
tags: []
sources: []
created: 2026-10-26T06:28:43Z
updated: 2026-10-26T06:28:43Z
---

# Exact port geometry and return tests

***

Write

\[
S(n)=\frac{3n+1}{2^{v_2(3n+1)}},\qquad
j(n)=\lfloor\log_2 n\rfloor,\qquad
D_j=[2^j,2^{j+1})\cap(2\mathbb Z+1)
\]

on positive odd integers. For a finite chart, let \(\tau(n)\) be the first
exit time from \(D_{j(n)}\) and \(E(n)=S^{\tau(n)}n\) its actual exit address.
Set \(\tau(1)=0\), \(E(1)=1\). An interior cycle is retained as an obstruction,
not assigned a finite exit time. A chart with no cycle visits distinct integers,
so \(\tau(n)\le 2^{j(n)-1}\) for \(n>1\).

Starting at a port p, concatenate charts whose exits are upward, stopping at
the first chart whose exit is downward, or at 1. If this climb is finite,
write q(p) for its final port and L(p) for its total number of odd-map steps.
Thus L(p)=0 and q(p)=p when the chart at p already exits downward.
Upward exits for S are skip-free in the annular index. A downward port p in
D_J, with e=E(p), is a non-return when h=j(q(e))<J, and a return when h>=J.
These definitions concern one actual positive integer trajectory.


## Local tests

The local geometry is as follows. An internal step
has valuation 1 or 2, forced by position relative to (2^(j+2)-1)/3. Internal
words avoid 11 and 222. At most one of the two candidate in-annulus inverse
branches is integral, so the internal graph consists of chains and possible
cycles. [[theory/g0_cycles/L368_locked_block_exclusion/_index|L368(i) gives the author-recorded exclusion of the latter]], at tier 0. Upward exits have valuation 1 and land in
the next annulus, in [2^(j+1),3*2^j), at an integer 5 mod 6.

The balanced-word argument uses the increasing degree-one lift obtained by
defining, for 0<=x<1,

    F(x)=log2(3*2^(j+x)+1)-j,

and extending by F(x+k)=F(x)+k for integers k. This extension is increasing,
including its upward jumps at integers.

The two lifted images after L iterations of starting fractions in [0,1)
differ by less than one; their integer parts, which encode the two letter
sums, differ by at most one. This concerns internal factors, not exit words.
The floor statement does not assert that the two integer values differ by less than one.

The exact finite screen reproduces

    (tau(7),E(7))=(1,11), (tau(11),E(11))=(1,17),
    W(7)=22, W(11)=34.

Thus W(11)<=W(7)/2 is false. For exit edges whose source is an odd integer
below 2048 and whose destination is not 1, there are 686 tested edges; the naive rule
fails on 481. The fixed linear-height rule at kappa=8 fails on 126. Those are
finite counts and prove no uniform bound.

## First-return order

For n in D_J let R_J(n) be the first later point in D_J, if there is one.
A direct import of the increasing-circle-map argument for a single internal
chart is false on this first-return map.

In D_4, the ordered inputs 19<25<27 have first-return images

    19->29, 25->19, 27->41->31,

so their image order 29,19,31 reverses the cyclic order. In D_5 the map is
not even injective:

    41->31->47,
    55->83->125->47.

The paths contain no intervening point of D_5, so these are genuine first
returns. The screen reconstructs the partial maps for J=3,...,9 and reports
these witnesses.

This defeats the proposed global orientation/injection property of R_J. It
does not refute a theorem specifically about the restriction of R_J to an
unknown hypothetical cycle; no such positive integer cycle is exhibited.
An acyclic partial map on a finite D_J has a finite combinatorial rank, but
proving that it is acyclic is still the cycle obligation. Even an acyclic
return map can hand off to arbitrarily high annuli, so that rank alone does
not imply anchored boundary tightness.

**Post-mortem.** The local rank-rotation mechanism depends on separated branch
images. Excursions create both overlap and interleaving. Preserve each return's
exact affine branch and its endpoint if trying a further arithmetic repair;
ordering returns by their integer sizes or pretending they form a rotation
loses an assumption that was essential to L368.

## Fixed labels and the original annuli

For every d>=1, n=10*2^d-1 satisfies S(n)=15*2^d-1. Both integers lie in
D_(d+3) and are congruent to -1 modulo 2^d. Thus a positive logarithmic
height term plus a correction constant on that common label increases.
Taking a larger fixed residue cutoff does not fix this stated same-label
rule. It does not rule out adaptive corrections retaining the full address.

## Infinite climbs and threshold crossings

Under finite local charts, an orbit avoiding 1 either has infinitely many
returns or eventually consists only of upward-exit charts. Otherwise the
heights at successive downward ports eventually decrease strictly forever.
An infinite pure climb would have only valuation letters 1 and 2; this
observation does not exclude it.

For an unbounded orbit and thresholds 2^J above its initial point, use its last upward crossing,
not its last entry into D_J. An unbounded positive integer orbit visits each
bounded set only finitely often: a repeated point would make it eventually
periodic. The last upward crossing lands in [2^J,3*2^(J-1)), at 5 mod 6,
and its subsequent orbit stays at least 2^J. The crossings are nested on
the same trajectory. A last entry into D_J can instead come from above,
so it does not have that asserted direction.
