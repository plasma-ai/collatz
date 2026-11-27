---
name: theory/g1_tower/L3914_unbounded_inverse_return_budget/_proof
desc: Whole inverse divisibility transfers to endpoint one, while explicit long odd runs supply the counterfamily.
tags: []
sources: []
created: 2026-10-28T01:15:06Z
updated: 2026-10-28T01:15:06Z
---

# theory/g1_tower/L3914_unbounded_inverse_return_budget/_proof

***

Write a length-L word v with q odd letters in ordinary coordinates as

```text
T_v(z)=(3^q z+A_v)/2^L,
```

where A_v>=0, and A_v>0 if q>0. Suppose q<=Q and its inverse at
x=1 mod3^Q is integral. The inverse
z_1=(2^L-A_v)/3^q of endpoint 1 is also integral.

Full divisibility forces the literal inverse steps. Remove trailing even
letters by doubling. Modulo three, the remaining numerator forces the
next odd inverse to be integral; divide by three and repeat for the
remaining odd steps. Each integral odd inverse of a positive integer
is positive and odd, and each even inverse is positive and even. Thus
z_1 is a positive integer and is a literal predecessor of 1.

For q>0 this gives

```text
1 <= z_1 = (2^L-A_v)/3^q < lambda = 2^L/3^q.
```

For q=0 the inverse simply doubles L times. In both cases
lambda>=1 and the inverse z at x satisfies

```text
z=lambda*(x-1)+z_1 >= x.
```

This proves the all-clock exclusion.

For the counterfamily, m=3^(-S) modulo 2^a is odd and positive.
The source u=2^S m-1 has exactly S initial odd steps. Their exit
is 3^S m-1, which is divisible by 2^a. Hence the literal word
1^S0^a maps u to x. Moreover

```text
x-u = [(3^S-2^(S+a))*m+2^a-1]/2^a > 0.
```

The identity v3(2^(3^r)+1)=r+1 follows inductively by factoring
z^3+1=(z+1)(z^2-z+1): when z=-1 modulo 3, the second factor
has 3-adic valuation exactly one. Thus 2^a=-1 modulo 3^Q.
Since S>=Q, x=-2^(-a)=1 modulo 3^Q, proving the claimed family.

If a head reaches a source below its endpoint, its first numerical
inverse return already has that property. For these endpoints no such
return can use at most Q odd steps, while the displayed finite head
guarantees that a return exists. The construction proves the absence
of a universal cap, not the existence of an infinite exceptional orbit.
