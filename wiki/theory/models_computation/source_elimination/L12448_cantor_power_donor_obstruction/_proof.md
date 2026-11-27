---
name: theory/models_computation/source_elimination/L12448_cantor_power_donor_obstruction/_proof
title: "Proof of L12448"
desc: "A two-block negative shadow set defeats all affine power-donor identities while leaving ordinary exponential intersection open."
tags: []
sources: []
created: 2026-10-30T02:00:00Z
updated: 2026-10-30T02:00:00Z
---

# Proof of L12448

***

## Two real and 2-adic contracting inverse blocks

For a=4 or 8, the inverse of the affine block O^a E is

    f_a(x)=[2^(a+1)x-(3^a-2^a)]/3^a.

It contracts in the real and 2-adic metrics. On I=[-2,-1] its disjoint
real images are

    f4(I)=[-43/27,-97/81],
    f8(I)=[-2443/2187,-6817/6561].

Every infinite block sequence defines a real companion in I and a
2-adic input with that literal parity word. The two words form a
prefix code, so distinct sequences give distinct 2-adic inputs.
Finite prefix balls are nested and compact; their limit set is a
Cantor set. Every first block has at least four O letters, giving
x=-1 modulo 16 and z=x+10 in 9+16Z_2.

Along each source word the real companion remains below -1, including
inside the blocks: after the final E it is in I, and before that E
the corresponding value is twice a value of I. Every intermediate O
value is also below -1. The real z companion is positive. For every
integer k, the donor real initial value 3^k z-1 is above -1, and both
3x+1 affine letters preserve (-1,infinity). Therefore no source/donor
word pair gives an affine identity: evaluate any claimed identity at
this real companion. This argument permits independent lengths.

For nonrational 2-adic z, an equality of two rational affine expressions
that is not an identity would force z to be rational. Removing the
countably many rational points leaves uncountably many numerical
nonmerger examples. These are 2-adic examples, not ordinary originals.

## Rational periodic examples

The native negative fixed point of O^a E is

    c_a=-(3^a-2^a)/(3^a-2^(a+1)), a>=4.

Prepending the inverse block O^4 E gives
x_a=(16/81)(2c_a+1)-1 and the displayed z_a=x_a+10. Its denominator
is odd, its exact initial O run is four, and its real orbit stays
below -1. Every donor starts above -1 and stays there. Thus no numerical
power-donor merger is possible at these rational points either.
They are distinct; the explicit formula is strictly monotone as
(2/3)^a decreases. At a=4, z=425/49 and x=-65/49.

## Transport into actual source prefix cylinders

For a native prefix W with affine data (3^a,beta,2^h), pull I back to
[( -2*2^h-beta)/3^a,(-2^h-beta)/3^a]. If adding 10 makes this
interval positive, the same argument places a Cantor obstruction in
the exact parity cylinder of W. Every intermediate real pullback
stays below -1: inverse O preserves that interval and inverse E
doubles it. The checker verifies this criterion at h=128 for the
three large packet fixtures, and at h=16,32 for j=0. This transports
an exception set near actual sources without asserting that the
actual ordinary source belongs to it.

## Ordinary intersection and controls

Eventually periodic codes give negative rational source points, so
cannot equal a positive ordinary source. An arbitrary nonperiodic
code is not excluded by this observation. A positive ordinary
realization would grow by at least 81/32 per block. No pointwise
ordinary exclusion theorem is supplied. Real contraction of inverse
maps and a zero-measure exceptional set do not supply it. Complete
3x-1 and 5x+1 cycle replays remain intact; no termination is inferred
from a formal or rational shadow.
