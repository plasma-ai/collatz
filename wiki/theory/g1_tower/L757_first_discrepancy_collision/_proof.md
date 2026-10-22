---
name: theory/g1_tower/L757_first_discrepancy_collision/_proof
title: First discrepancy and evaluated height
desc: |
  A separated first discrepancy determines the exact valuation
  of a rational comparison error, which transfers to any colliding
  row and then to its coefficient height.
tags: []
sources: []
created: 2026-10-20T20:19:31Z
updated: 2026-10-20T20:19:31Z
---

# First discrepancy and evaluated height

***

This is the author proof of
[[theory/g1_tower/L757_first_discrepancy_collision/_index|L757]],
by Plasma AI. The notation and hypotheses are those on the card.

Since B(0) is odd, its inverse power series has coefficients in
Z_(2). Evaluation at q converges in Q_2, B(q) is a 2-adic
unit, and this evaluation agrees with the rational function.
The first nonzero term of H(q)-G(q) has valuation aj+tau.
Every later term has valuation at least

```text
a(j+1)+gamma > aj+tau.
```

Consequently

```text
v_2(H(q)-G(q))=aj+tau.                              (1)
```

Put E=QH-P. It is an integer polynomial divisible by z^M,
so v_2(E(q))>=aM. The collision assumption gives

```text
E(q)=Q(q)[H(q)-G(q)].
```

Both factors on the right are nonzero. Equation (1) proves

```text
v_2(Q(q))>=a(M-j)-tau.                              (2)
```

The integer N=D^ell Q(q) is nonzero. As D is odd,
v_2(N)=v_2(Q(q)). Therefore

```text
2^(a(M-j)-tau) <= 2^v_2(N) <= |N|
  <= C D^ell sum_(i=0)^ell q^i
  <= C D^ell/(1-q).
```

This also covers a negative exponent on the left.
No real sign of P, Q or the comparison value was used.

The gap condition cannot be replaced by the assertion that a
first discrepancy exists. For example, take

```text
F(z)=1/(1-z),
G(z)=F(z)+(Dz-x)z^j,       j>=1.
```

For M>j+1 take the integer polynomial
H=(1-z^M)/(1-z). The first nonzero coefficient of H-G
is x at index j, with valuation a. The next coefficient is
-D, with valuation zero. Those two evaluated terms cancel.
In fact

```text
H(q)-G(q)=-q^M/(1-q),       v_2(H(q)-G(q))=aM.
```

The row (1,1-z) has order-M contact with H and its
nonzero evaluation represents G(q)=F(q). If one omitted
the gap condition, the asserted height inequality would be
2^(a(M-j-1))<=D/(1-q), which fails for sufficiently
large M. Here tau=gamma+a, the excluded boundary.
This refutes only removal of that hypothesis, not a
binary-specific correction theorem.
