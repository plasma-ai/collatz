---
name: theory/g2_divergence/L4547_smooth_core_grand_orbit_minimum/_proof
title: "Smooth-core normalization — argument"
desc: "An all-odd ordinary ancestor realizes every smooth-core order."
tags: []
sources: []
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:10:00Z
---

# Smooth-core normalization — argument

***

For T(x)=(3x+1)/2 on odd x and x/2 on even x, let

    d(x)=v2(x+1), u(x)=(x+1)/2^d(x),
    x+1=2^a 3^b w, gcd(w,6)=1,
    Psi(x)=(w,a+b), phi(x)=w.

All orders are lexicographic. A positive grand orbit is the set of positive
integers sharing a forward iterate with one fixed positive integer. It is
closed under forward steps and positive ordinary predecessors.

For y>0 define z=2^(a+b)w-1. If a+b=0 then y=w-1>0 and z=y;
otherwise z>=1. For 0<=i<=b, the proposed iterate is

    T^i(z)=2^(a+b-i)3^i w-1.

For i<b its power of two is positive, so the next step is literally odd.
At i=b it equals y. Thus z is a positive ordinary ancestor and its order
is (w,a+b)=Psi(y). Also Psi(y)<=(u(y),d(y)): if b=0 these agree, and
if b>0 the first coordinate decreases strictly from 3^b w to w.

Both sets of orders have minima by well-ordering of pairs of nonnegative
integers with positive first coordinate. Let m be the least ordinary order
on G. Since every Psi(y) is an ordinary order attained in G, m<=Psi(y).
At an ordinary minimizer n, Psi(n)<=(u(n),d(n))=m. Hence equality holds,
proving [[theory/g2_divergence/L4547_smooth_core_grand_orbit_minimum/_index|the stated minimum identity]]. In particular b=0 at n, or the first coordinate
would drop. This proves the full ancestor floor, including sources larger
than n in the usual order. The proof works unchanged for any nonempty set
closed under positive ancestors.

**Use and limit.** A later state with smaller Psi supplies a positive
ancestor of smaller original order. No such later state is supplied by
this normalization. A finite forward floor is a weaker hypothesis than
the floor over every positive ancestor and every future state.

**Controls.** For the native 3x-1 map the centered coordinate is x-1;
x=1 must be separated because its centered coordinate vanishes. The
positive cycle 5,7,10 remains a cycle and retains its own minimum. For
5x+1 the odd branch does not multiply x+1 by 5/2. The present all-odd
identity therefore cannot be imported unchanged into that control.
