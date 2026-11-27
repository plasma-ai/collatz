---
name: theory/spine_potential/L8954_even_resolvent_domination/_refutation
desc: "No constant multiple of the complete even resolvent dominates the incoming half-descent measure. Complete argument and scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8954_even_resolvent_domination/_refutation

***

The natural repair of the already-failed comparison b<=Cv is

```text
b(y) <= C W_E(y),
W_E(y)=sum_(r>=0)2^(-r/4)v(2^r y).
```

W_E keeps every even tower and is summable, since
sum_y W_E(y)<=||v||_1/(1-2^(-1/4)). Nevertheless this comparison
is **FALSE for every finite C**, not merely at a particular constant.

For J=3 mod32, J>=3, put

```text
m_J=3^J-1,
y_J=(3^(J+2)+13)/128.
```

Since 3^32=1 mod128, each m_J is 26 mod128 and m_J>=26.
For m=m_J the eight consecutive states are

```text
m, m/2, (3m+2)/4, (3m+2)/8, (3m+2)/16,
(9m+22)/32, (9m+22)/64, (9m+22)/128.
```

Their first seven native parity inputs are E,O,E,E,O,E,E. They form
three actual first half descents, at ordinary times 1,4,7:

```text
m_J -> (3^J-1)/2 -> (3^(J+1)-1)/16 -> y_J.
```

The intermediate inequalities show that none of the three resets
occurs earlier. The total coefficient is exactly 9/128. Hence

```text
b(y_J) >= 2^J 3^(-5J/4)(9/128)^(1/4).               (EC1)
```

The new affine center +13 is essential. It is not an even translate
of the original -1 center. Here is a bound for the COMPLETE W_E,
including arbitrarily high even ancestors:

```text
W_E(y_J) < 70 y_J^(-5/4).                           (EC2)
```

For J>=35 set R=floor(4J/3). The exact inequalities

```text
141*2^floor(4*35/3)<3^37,       3^32>2^43
```

give 141*2^R<3^(J+2) for all J in the indicated progression. For
0<=r<=R,

```text
128(2^r y_J+1)=2^r 3^(J+2)+(13*2^r+128),
v_3(2^r y_J+1)=v_3(13*2^r+128)<J+2.
```

Using 2^v_3(z)<=z^(2/3), with 141^(2/3)<28, the low part is bounded by

```text
28 y_J^(-5/4) sum_(r=0)^R 2^(-5r/6).
```

For all r, without any restriction on the valuation,

```text
2^(-r/4)v(2^r y_J) <= y_J^(-7/12)2^(-5r/6).
```

The high tail, after dividing by y_J^(-5/4), is at most

```text
y_J^(2/3) 2^(-5(R+1)/6)/(1-2^(-5/6))
  < [3^(4/3)/16] [3^(2/3)/2^(10/9)]^J
                                  /(1-2^(-5/6))
  < 1/(1-2^(-5/6)).
```

The last inequalities use y_J<=3^(J+2)/64, R+1>4J/3,
3^6<2^10 and 3^4<16^3. Since 2^(-5/6)<4/7, the sum of both parts
is less than (28+1)*7/3<70, proving (EC2). For J=3, y_J=2 and the
unrestricted high-tail bound alone is already less than 70y_J^(-5/4).

As y_J>=(9/128)3^J, (EC1)--(EC2) give

```text
b(y_J)/W_E(y_J)
  > (2^J/70)(9/128)^(3/2) -> infinity.              (EC3)
```

A small explicit certificate in this family is

```text
J=35,
m=50031545098999706,
y=3517843014773417,
time=7, odd steps=2, reset times=1,4,7.
```

The rational fourth power of the lower bound in (EC3) exceeds 10^24,
so b(y)>10^6 W_E(y). The checker reconstructs only the seven required
steps; no eventual termination of this large source is assumed. The
infinite even-resolvent upper bound is analytic, not a finite sum
masquerading as the full comparator.

Scope and post-mortem: this refutes a specific complete comparator,
not the l1 norm or subcritical moments of b. The source prices pay
the sparse family globally. Adding only even-tower corrections loses
new affine centers made by later odd edges. The repair must keep those
centers or use an aggregate source estimate such as L8953's subcritical moment bound; it cannot
replace b by a constant multiple of W_E.
