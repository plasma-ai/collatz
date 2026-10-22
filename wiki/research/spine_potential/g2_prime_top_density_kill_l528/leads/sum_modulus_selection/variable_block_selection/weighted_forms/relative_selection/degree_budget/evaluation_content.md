---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/degree_budget/evaluation_content
title: A common evaluation divisor can contain an exceptional prime
desc: |
  A literal normal 63-bit prefix forces an extra factor five in the
  full seed-line evaluation lattice. This defeats prime-support-only
  denominator clearing; it does not refute a bounded simultaneous
  lift for an actual infinite positive source.
tags: []
sources: []
created: 2026-10-21T12:18:19Z
updated: 2026-10-21T12:18:19Z
---

# A common evaluation divisor can contain an exceptional prime

**Standing.** Author-recorded finite obstruction by Plasma AI. The
literal prefix, rational normality, finite positive realizer and
modular implication below are checked exactly. No uniform height
lower bound or infinite positive realizer is claimed.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/degree_budget/_index|simultaneous degree-budget construction]]
needs an integral joint root with a nonzero quotient evaluation.
One proposed way around the large denominator of a single Hermite
pivot was to use all evaluated denominators and their common divisor.
A tempting stronger premise was that, after the fixed seed direction
and powers of two and three are removed, that common divisor has no
additional prime. This premise already fails for the complete
seed-line lattice. Bounding only a selected basis cannot repair it.

## A literal normal source

Use r=21, s=32, d=42 and N=64. The 63 source bits are

~~~text
001101010010000111110111110000100101011000011010100100001111101
~~~

Form S_j and b_j=(2/3)^S_j, including b_0=1, and use exactly
the centered lift in the linked page. The shifted Hankel matrix
(b_(i+j+1)) of size 32 is nonsingular over Q; the retained
checker verifies a nonzero determinant after integral clearing.
Thus s is an aligned normal index.

For a compact description of the finite-field identity, let
a_0=1 and, for 1<=j<41, set a_j=1 if j is a nonzero square
modulo 41 and a_j=-1 otherwise. Extend a with period 41.
The displayed bits equal 1 precisely when a_j differs from a_(j+1).
Since 2/3=-1 modulo five, b_j=a_j modulo five through j=63.
This finite identity is checked directly; no theorem about character
sequences is a premise.

Work in F_5[X], with coefficients listed from constant term upward.
The polynomials

~~~text
q=(1,4,0,2,3,3,0,0,3,4,2,3,1,2,0,0,2,2,3,0,1,4),
p=(1,0,0,0,2,3,2,2,2,1,2,0,2,4,2,2,0,4,3,0,1)
~~~

satisfy

~~~text
q(X) sum_(j=0..40) a_j X^j = p(X)(1-X^41),
deg q=21, deg p=20, q(3)!=0, p(3)/q(3)=1.           (1)
~~~

Consequently qF-p has order at least 64 modulo five, on the
specified prefix. This is a source-specific rational relation,
not a lift of a modular kernel vector.

## The factor applies to every integral seed-line pair

Let Q,P be any integral polynomials of degrees at most 42 with
QF-P of order at least 64 over Q. Reduction modulo five is legal
because every b_j has a power-of-three denominator. The polynomial
qP-pQ has order at least 64 modulo five and degree at most 63.
It is therefore identically zero. Since x=512/729=3 modulo five,
(1) gives

~~~text
P(x)=Q(x) mod5.                                    (2)
~~~

In particular (2) applies to every centered integer order pair,
regardless of height.

A positive literal finite cylinder for the displayed prefix has
initial anchor

~~~text
Z_0=702414400575272643660824379644859317273189658649236379819887912904266277814174378671073299027163487758618183206812610669011285210107670587860201204248909077484712439293852194439164.
~~~

It is the least positive anchor obtained from the expanded parity
cylinder. The checker verifies all 189 individual depths and the
positive integer intermediate anchors. Set A=217-128Z_0. Then
A=0 modulo five, whereas 217=2 modulo five.

For every such order pair satisfying the exact seed-line equation
AQ(x)-217P(x)=0, reduction using (2) forces

~~~text
Q(x)=P(x)=0 mod5.
~~~

Equivalently, both cleared integers 729^42 Q(x) and
729^42 P(x) are divisible by five. This applies to the full
intersection of the centered integer order lattice with the
seed line, not merely to an emitted generating family. It has
nonzero evaluated vectors: normality supplies evaluated rank two
for the full rational order space, so its intersection with the
specified line maps onto that line over Q; clearing denominators
puts a nonzero vector in the centered integer lattice.

The primitive direction of the line has first coordinate
217/gcd(217,A). It has no factor five. Powers of two or three
cannot remove the extra factor either. Thus the proposed
prime-support assertion is false.

## Scope and post-mortem

The common-divisor proposal tried to pay all Hermite denominators
once through the actual integral evaluation image. The calculation
shows why a prime-support shortcut does not suffice: a rational
relation modulo an additional prime traps the entire seed-line
image, even though the source is normal over Q and its prefix has
a positive literal realization. The counterexample needs no modular
rank-to-integer-lift inference.

This finite prefix may be continued arbitrarily as a formal source.
Its displayed positive anchor is proved to realize only this finite
prefix. The example is not an actual all-bounded U_2 with the
hypothetical eventual forcing line, is not an infinite positive
realizer, and is not asserted to pass original SM jump or collision
conditions. It refutes the stated source-only clearing step, not
the commissioned uniform exclusion.

A prime-aware simultaneous construction could still succeed. It
must bound the integral class and any accumulated prime-power cost
within the actual-degree budget, and preserve a nonzero quotient.
Knowing the image modulo five, or even knowing its exact scalar
content, does not supply such a class. The present test leaves that
construction open and supplies no reason to repeat a finite census
as a substitute for it.
