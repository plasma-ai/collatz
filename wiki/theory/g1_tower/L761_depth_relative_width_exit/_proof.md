---
name: theory/g1_tower/L761_depth_relative_width_exit/_proof
desc: |
  A real tail estimate bounds the candidate value; exact 2-adic
  depth then forces denominator growth, independently of sign.
tags: []
sources: []
created: 2026-10-20T21:31:09Z
updated: 2026-10-20T21:31:09Z
---

# theory/g1_tower/L761_depth_relative_width_exit/_proof

***

Use the notation of
[[theory/g1_tower/L761_depth_relative_width_exit/_index|L761]].
All real absolute values in this proof refer to rational values
at the positive real number q. They are not evaluations of an
infinite 2-adic sum in the real field.

## The real bound

Extend the finite coefficient prefix by any further choices
of the ratios one and two, and write F(z)=sum_(i>=0)c_i z^i.
Since 1<=c_i<=2^i, this auxiliary series converges at q and

```text
1/(1-q)<=F(q)<=1/(1-2q).
```

The coefficients of QF-P below M vanish. Since deg P<M,
every coefficient at index n>=M has absolute value at most

```text
sum_j |Q_j| c_(n-j)<=2^n N(Q).
```

Here n-j>=0 because deg Q<M. Summation gives

```text
|Q(q)F(q)-P(q)|<=E,
|P(q)/Q(q)-F(q)|<=1/eta.
```

Because a>d, one has q>u. Hence (1-u)F(q)>1 and

```text
0<(1-u)F(q)-1<=(2q-u)/(1-2q)<1.
```

It follows by the triangle inequality that

```text
|xi+1|<=(2q-u)/(1-2q)+(1-u)/eta=V<1+1/eta.           (1)
```

No sign assumption on P(q)/Q(q) or xi was used.

## Exact depth and the literal value

For reduced y=A/B with B positive and odd, exact depth d means
that A+B is a nonzero integer with v_2(A+B)=d. Therefore

```text
2^d<=|A+B|=B|y+1|.                                  (2)
```

If y=xi, (1) and (2) imply B>=2^d/V. Also

```text
I=B D^(ell+1) Q(q) [y-xi].                          (3)
```

The prefactor in (3) is nonzero, proving the stated
nonvanishing criterion. For the sequential consequence use

```text
2^d/V > 2^d eta/(1+eta).                            (4)
```

Thus its lower bound eventually exceeds any fixed denominator
bound. No claim that the auxiliary real series equals the
literal 2-adic seed was made.

## Depth of the rational row value

It remains to justify the last assertion, which does not
assume that xi is a literal seed. Put J=D^ell Q(q). It is a
nonzero integer, and D is odd. Thus

```text
2^(v_2(Q(q)))<=|J|<=C D^ell/(1-q)<2^(aM-d),
v_2(Q(q))<aM-d.                                    (5)
```

The row contact, integer coefficients and v_2(q)=a give

```text
v_2(P(q)/Q(q)-H_M(q))>=aM-v_2(Q(q))>d.              (6)
```

On the other hand H_M(q)-1 has valuation at least a>d, and
u has valuation d. Consequently

```text
1-(1-u)H_M(q)=u-(1-u)[H_M(q)-1]
```

has exact valuation d. Equation (6) changes it only by a
term of valuation greater than d, so v_2(xi+1)=d.
In particular xi is 2-integral and has odd reduced
denominator. Apply (2) to xi and then (1).

The strict inequality in (5) is a sufficient height condition,
not a necessary condition for the literal test. The first part
of the claim uses the literal seed's given exact depth and
does not require (5).
