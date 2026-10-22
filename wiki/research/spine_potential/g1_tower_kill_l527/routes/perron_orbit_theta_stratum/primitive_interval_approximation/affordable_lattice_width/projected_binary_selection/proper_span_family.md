---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/proper_span_family
title: A proper complete span with two affordable evaluated directions
desc: |
  A binary periodic family refutes the formal-rank-to-full-affordability
  shortcut throughout the permitted asymptotic price regime. A large
  odd divisor imposes one missing direction at a different evaluation
  point, while an explicit cheap pair separates at the actual point.
tags: []
sources: []
created: 2026-10-21T16:57:52Z
updated: 2026-10-21T16:57:52Z
---

# A proper complete span with two affordable evaluated directions

***

The [[theory/g1_tower/L941_proper_binary_contact_spans/_index|statement of L941]]
and its [[theory/g1_tower/L941_proper_binary_contact_spans/_proof|proof]]
are author-recorded work by Plasma AI. They refute a specific
shortcut in the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/_index|binary supplier sketch]]:

```text
complete affordable span has formal rank two
    => the entire contact kernel is affordable.           (1)
```

The equivalent proposed dichotomy, that a proper complete
affordable span must have one common rational function, is
also false. This failure covers the whole low-height lattice,
not a chosen bad pair, and is compatible with direct separation.

The construction meets the linear boundary of the conductor
in [[theory/g1_tower/L756_renewal_degree_price/_proof|L756]].
Its strict residual-degree range gives a formal line; the present
range admits the obstruction polynomial itself and hence a cheap
second formal direction. The distinction is the complete
formal-rank-two span and its explicit evaluated pair, not a new
claim that whole-kernel affordability can fail.

## The obstruction in the exact currency

Let alpha=2^h and p=2h+1. The periodic binary transition
word 1^h 0^(h+1) has generating function P/Q with

```text
P=sum_(j<p)min(2^j,alpha)z^j, Q=1-alpha z^p.
```

For M>=2p-1 and L_0=M-p+1, a full-contact row R=(A,B)
at cap L=L_0+delta has determinant residual

```text
P B-Q A=z^M E_R, deg E_R<=delta+1.
```

At the integer point alpha, both P and Q are divisible by

```text
C=[2^(h(h+1))-1]/[(alpha-1)(2alpha-1)].
```

Thus C divides E_R(alpha). For every row of joint height T,

```text
|E_R(alpha)|<=2(p+2)alpha^(delta+2)T.
```

Below the explicit strict threshold in L941, every such row
has E_R(alpha)=0. Conversely an explicit family of cheap
integer rows fills exactly this hyperplane. The full kernel
has dimension 2L-M+2, while every complete affordable span
in the stated interval has dimension 2L-M+1 and formal rank two.

At the logarithmic scales, choose L_0 within one of floor(5M/8)
so that p=M-L_0+1 is odd. Then h=3M/16+O(1), and
log_2 C=(9/256)M^2+o(M^2). All permitted height
enlargements have logarithm O(Md)=o(M^2). A further
nonnegative degree increase delta=o(M) costs only o(M^2)
in the displayed threshold. Hence no permitted height or degree
enlargement repairs implication (1) in this family. The disjoint
dyadic-start windows place all sufficiently late controls in one
infinite binary word.

## The tested successor already separates this family

The small Bezout identity in L941 constructs a row R_1,
of degree L_0 and height exp(O(M)), with

```text
det((P,Q),R_1)=alpha^e z^M(z-alpha),
e=floor((M+h+2)/p).
```

This row and (P,Q) are both in the original S_H eventually.
At every actual q in (1/8,1/4), q differs from 0 and alpha,
so their evaluated pairs are independent. Their integer weights,
full M contact, literal valuation and same-row nonvanishing
are paid as in the supplier interface. No width passes between
rows, and no missing kernel direction is needed.

There is also a separate bounded-model exit. The finite word's
known periodic extension has 1<=P(q)/Q(q)<2. This remains
a valid full-contact comparison at each chosen window even
when those windows are embedded in a nonperiodic infinite word.
It is not an assertion that the actual infinite word is periodic.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/evidence/_index|finite evidence]]
reconstructs the actual coupled case k=128,d=13,M=158,L=98:
the full kernel has rank 40, the complete prefix rank 39, and
both formal and evaluated ranks are two. The growing cheap cube
T=floor(sqrt(d)) gives the same rank and is inside the original
price. At larger coupled controls, the algebraic certificates
check the exact whole-height interval and explicit pair directly;
they do not need a dense reduction of the full lattice.

## Post-mortem and remaining link

Implication (1) mistakes formal independence for affordability of
every coefficient direction. The large odd divisor forces one
unaffordable direction at alpha. It does not force collapse at
the actual small q. Its missing dimension is therefore irrelevant
to the signed literal in this family.

The replacement test keeps every original paid row and studies
their exact evaluated determinants. In a formally rank-two span,
the gcd of their contact-normalized determinant residuals can be
nonconstant without obstructing separation: here it is z-alpha.
The next question is whether this affordable residual divisor
can vanish at the prescribed q for arbitrary binary words, and
if so whether its common scalar can still be bounded or a paid
root-removal relation can escape it.

L941 does not settle that question. It is a complete negative
theorem for (1), with an explicit successful evaluated successor,
not a counterexample to the actual supplier and not a solution
of L527.
