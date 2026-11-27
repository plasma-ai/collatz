---
name: theory/g2_divergence/L4904_three_divisible_proper_height_donor/_proof
title: "A three-divisible source class has a cheaper common-future donor: proof"
desc: A literal nine-step donor joins the first forward state while reducing a proper integer source height by a factor greater than 512.
tags: []
sources: []
created: 2026-10-27T09:50:00Z
updated: 2026-10-27T09:50:00Z
---

# A three-divisible source class has a cheaper common-future donor: proof

***

Let n=435+648h with h>=0 and put m=(256n+15)/81. The congruences
n=3 mod 8 and n=30 mod 81 are exactly this progression. They make m a
positive integer greater than n. In shifted coordinates

```text
n+1=4*((n+1)/4),       m+1=32*(8n+3)/81.
```

Both parenthesized odd parts are positive odd integers. Thus d(n)=2 and
d(m)=5. Five consecutive odd steps from m are literal and send its shifted
value to 3*(8n+3). Their unshifted endpoint is 24n+8=8(3n+1).
Since n=3 mod 8, v2(3n+1)=1. Four following even steps are therefore
literal and yield (3n+1)/2=T(n). The complete word is OOOOOEEEE.

The proper height J(x)=2^d(x)*oddpart(x+1)^9 is an integer at least x+1.
Its ratio is exactly

```text
J(m)/J(n)=(2^48/3^36)*((n+3/8)/(n+1))^9 < 1/512,
```

because the second factor is less than one and 2^57<3^36. The original
source m is paid before its whole nine-step prefix, even though m>n.

Common future transfers divergence and the cofinal bounded-depth pd
property: after joining, the entire tails agree. Therefore a minimum-J
member of a hypothetical divergent H2 class cannot lie in this progression.
The minimum exists because J is proper. This excludes one residue class;
it is not a coverage theorem for all such minima.

## Controls and integrality

The ternary guards and literal parity word are indispensable: neither the
signed nor quinary control has the stated affine endpoint or ratio. An
isolated cheaper common-future pair would not exclude those controls' cycles
or divergent paths. Integer congruences are used to obtain one positive
original source m and every exact step; a rational inverse or freely changed
endpoint is insufficient.

For the four finite controls n=435,1083,1731,2379, complete terminal
trajectories give full D(n)=6, so the guard is compatible with present
domination at depth 2. These finite controls do not establish arbitrary
guard occurrence. The all-progression statement follows from the proof
above. ∎
