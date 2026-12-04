---
name: theory/models_computation/L9631_twisted_cycle_transfer/_refutation
title: "Argument for L9631"
desc: "an S-unit Galois twist need not preserve native integrality."
tags: []
sources: []
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:15:00Z
---

# Argument for L9631

***

Take w=0101011011011, g=0101011101011 and (p,k)=(13,8). In the field
beta^8=8192, the stated identity holds with

    epsilon=-1-beta/2-beta^2/8-beta^3/32-beta^4/64-beta^5/256.

Its inverse is

    -2+beta/2-beta^2/8+beta^3/16-beta^4/32
      +3*beta^5/256-beta^6/256+beta^7/1024.

Exact reduction modulo Y^8-8192 verifies both identities. At d=233 the
source is the ordinary cycle through 1907, of maximum 6418. Its
numerator F_w(3)=44926 is divisible by the required effective modulus
7. But F_g(3)=41470 is 2 modulo 7, so the target is not integral.
Its first phases are 41470/7,20735/7,31918/7, and its maximum is
45646/7.

The source zero is at the evaluation beta=3 modulo 7. Twisting moves
it to beta=-3, where F_w(-3)=-5486 is nonzero modulo 7. Norms and
global S-unit identities do not preserve the needed evaluation prime.
For a root-of-unity twist to preserve that prime, the root must reduce
to 1. At a residue characteristic prime to its order this is impossible
for a nontrivial root. Ramified primes would still require the whole
prime-power congruence. L9624 repairs transmission by keeping the
original evaluation point, without claiming universal target existence.
