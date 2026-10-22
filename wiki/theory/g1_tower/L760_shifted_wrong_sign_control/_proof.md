---
name: theory/g1_tower/L760_shifted_wrong_sign_control/_proof
title: A wrong-sign row after one literal run
desc: |
  Shifting a known proper rational model preserves its wrong
  sign while making its leading coefficients satisfy the
  preceding-run congruence exactly.
tags: []
sources: []
created: 2026-10-20T20:19:31Z
updated: 2026-10-20T20:19:31Z
---

# A wrong-sign row after one literal run

***

This is the author proof of
[[theory/g1_tower/L760_shifted_wrong_sign_control/_index|L760]],
by Plasma AI. Use the card's constants and put

```text
P_0=1-9z+16z^2-10z^3+30z^4.
```

Direct subtraction gives P=(P_0-Q)/z. The first ten
coefficients of P_0/Q are

```text
1,1,2,2,2,4,8,16,32,32.
```

Consequently the first nine coefficients of P/Q are the
coefficients of H on the card. They start with one, and
each successive ratio is one or two. This proves the
order-nine contact.

Write

```text
p_0=D^4 P_0(q),    p=D^4 P(q),    j=D^5 Q(q).
```

These are integers. The exact finite evidence recomputes

```text
2^(a+2)<D<2^(a+3),     p_0<0,     j>N>0.            (1)
```

The power bracket proves the floor and interval assertions.
Homogenizing P=(P_0-Q)/z gives

```text
x p=D p_0-j.
```

Thus p<0 and P(q)<0<Q(q). Moreover

```text
xi=-N p/j >0.
```

Reduction modulo 3 uses the leading coefficients:

```text
p=16x^4 mod D,      j=-16x^5 mod D.
```

Both are units at 3, as is N. It follows that xi is a
3-unit and

```text
xi=2^d (16x^4)/(-16x^5)
   =-2^(-g) mod D.
```

This is exactly the preceding-run congruence for a
depth-d run with gap g.

Finally Res(P,Q)=512, checked by an exact polynomial
resultant calculation. Hence P,Q are coprime. The integer
j is odd because Q(0)=1, and it is a 3-unit by its leading
coefficient. Any prime dividing gcd(p,j) is different from
2 and 3 and would divide the resultant; there is none.
Therefore the reduced denominator of xi is

```text
j/gcd(j,N) >= j/N >1.
```

This proves nonintegrality without mistaking the preceding-run
congruence for a full literal-realizer certificate.

The finite input (1) concerns one explicitly stated depth.
The evidence tests it afresh with exact integers; there is
no claim that the contact length scales with that depth.
