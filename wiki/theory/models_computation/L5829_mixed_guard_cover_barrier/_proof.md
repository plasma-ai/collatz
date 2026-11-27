---
name: theory/models_computation/L5829_mixed_guard_cover_barrier/_proof
desc: "A slope obstruction at a mixed guard point and explicit integer reflection certificates in every finite neighborhood."
tags: []
sources: []
created: 2026-10-27T12:45:00Z
updated: 2026-10-27T12:45:00Z
---

# theory/models_computation/L5829_mixed_guard_cover_barrier/_proof

***

Let o,u,p denote the formal forward S branches. At the binary coordinate -1,
every actual branch is o and o(-1)=-1. Thus a valid forward word is f=o^t.
If its inverse part has a divisions and binary cost b, the full multiplier is

$$A=(3/2)^t2^b/3^a,\qquad b\geq a.$$

If a<=t, then A>=(3/2)^(t-a)>=1. Suppose instead a>t. At the ternary
coordinate 1, the inverse part starts from the dyadic number

$$o^t(1)=2(3/2)^t-1.$$

Every stated ternary guard makes the next value dyadic. For t>=1 the initial
denominator exponent is t-1. Each inverse P or U reduces a nonzero binary
denominator exponent by at least one, and V reduces it by one, so an integer
is reached before more than t-1 V moves. Before that point P and U increase
positive values and V is increasing. The first integer is therefore at least

$$V^{t-1}(o^t(1))=2.$$

Subsequent guarded integer inverses remain at least 1: zero has only zero
as a forward ancestor. For t=0 the same lower bound 1 holds from the start.
The total map in coordinates w=n+1 is $w\mapsto Aw-D$ with D>=0, since
o scales w and inverse P,U subtract positive constants while V scales it.
Hence its value at n=1 satisfies

$$2\leq G(o^t(1))+1\leq2A,$$

again giving A>=1. If A=1, unique prime factorization forces a=b=t;
the inverse word is V^t and cancels o^t exactly, so B=0.

Now take any finite certificate list. Its forward and inverse guards depend
on finitely many binary and ternary digits and are clopen. Each contracting
word is invalid at (-1,1), so a common finite neighborhood excludes all such
words. A listed word with A>1 fails to descend beyond a fixed integer size;
a listed word with A=1,B<0 is also invalid at the mixed point and can be
excluded by a neighborhood. The remaining slope-one words cannot descend.
The Chinese remainder theorem supplies arbitrarily large positive integers
in the common neighborhood. This proves the finite-list assertion.

Conversely, choose odd h>=k with h=1 mod(2*3^(ell-1)) and let n=2^h-1.
The order of 2 modulo 3^ell divides 2*3^(ell-1), so n=1 mod3^ell,
while n=-1 mod2^k. Its h odd steps reach 3^h-1=2 mod4. One p step
followed by inverse U V^(h-1) gives 2^(h-1)-1=(n-1)/2. Every guard is
literal and the smaller endpoint is nonnegative. Increasing h makes n
arbitrarily large. Therefore an open neighborhood of the mixed point cannot
be labeled uniformly uncovered. Isolation within the set of uncovered
mixed points is a different question and is not asserted.
