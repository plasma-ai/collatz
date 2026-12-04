---
name: theory/models_computation/L9916_odd_core_rank_normalization/_proof
title: "Proof: Lossless odd-core normalization of the unit rank"
desc: "A complete odd/even run reduces the full even-unit payment problem without losing existence and pays all halving edges identically."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T00:42:45Z
---

# Proof: Lossless odd-core normalization of the unit rank

***

Write T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n>1; halt at 1.
A ternary unit is a positive integer not divisible by 3. For odd n>1,
write n+1=2^k u with u odd and set E(n)=3^k u-1. For even n and 1,
put E(n)=n and k(n)=0. Direct iteration gives exactly k consecutive odd
steps ending at E(n). Every intermediate integer is positive and a
ternary unit when the source is one.

For an odd unit m>1 write

```text
m+1=2^k u,     3^k u-1=2^a m',
u,m' odd,     k,a>=1,     U(m)=m',     w(m)=k+a.
```

This is the actual complete odd run followed by the complete even run.
It is total without asking whether the subsequent orbit terminates.
The integer m' is a positive ternary unit: 3^k u-1 is -1 modulo 3,
and removing powers of 2 preserves being a unit. The only halt endpoint
is m'=1; neither U(1) nor v2(0) is used.

Given F from odd units to the naturals with F(1)=0, define

```text
S(1)=0,     S(2^b m)=b+F(m),   b>=1, m odd.
```

If b>=2, n/2 remains even and S(n)-S(n/2)=1. If n=2, the rank
values are 1 and 0. For n=2m, m>1 odd, the even-source obligation is

```text
S(2m) >= S(E(m))+k(m)+1
iff 1+F(m) >= a+F(m')+k+1
iff F(m) >= F(U(m))+w(m).
```

These cases exhaust the even units at every height. The familiar odd
lift R(n)=S(E(n))+k(n) pays exactly one on every odd unit edge, because
its target has the same even exit and one fewer remaining odd steps.
Thus the one family of odd-core inequalities supplies all unit edges.

The normalization loses no existence. Let S_old be any natural paying
even-unit reserve with S_old(1)=0. Put F(1)=0 and
F(m)=S_old(2m)-1 for m>1. This is natural by the positive edge cost.
If U(m)>1, the a-1 intervening even edges give
S_old(E(m))>=S_old(2U(m))+a-1. Substitution gives the required
F(m)>=F(U(m))+k+a. If U(m)=1, the halving chain to 1 gives
S_old(E(m))>=a, with the same conclusion. A general initial value
S_old(1)>=0 can also be accommodated by this construction; fixing it
to zero imposes no existence loss.

Finally, an ordinary positive nonunit n reaches its first unit e(n)
after v2(n)+1 steps. Before that exit use the lexicographic natural pair
(R(e(n)),v2(n)+1); on units use (R(n),0). The second coordinate pays
before the exit and the first pays afterward. Well-foundedness proves
termination if the odd-core inequalities are proved. This is an existence
reduction, not an obstruction to constructing a rank, and gives no strictly
weaker keystone assertion for a particular finite algebra.


## Verification record

Author-recorded argument. The [[research/models_computation/nonlinear_divisibility_reserves/joint_energies/odd_core/evidence/_index|exact evidence]]
checks only its stated finite inputs and arithmetic reductions. No independent
review or formal verification is asserted.
