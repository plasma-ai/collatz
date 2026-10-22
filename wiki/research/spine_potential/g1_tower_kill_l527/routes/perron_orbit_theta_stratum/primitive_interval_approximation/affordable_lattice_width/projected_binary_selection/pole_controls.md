---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/pole_controls
title: Complete lower-cap pole controls and paid companions
desc: |
  Two entire binary contact lattices refute a pole-free inference from
  sub-half model degree. One additional degree supplies explicit cheap
  independently evaluated companions. The larger target caps are direct
  separation cases, so these controls do not obstruct that supplier.
tags: []
sources: []
created: 2026-10-21T16:57:52Z
updated: 2026-10-21T16:57:52Z
---

# Complete lower-cap pole controls and paid companions

***

These author-recorded controls by Plasma AI test a proposed link in the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/_index|binary supplier sketch]]:

> A coprime rational model of degree below half its binary contact
> has no pole in (1/8,1/4), or more strongly no pole of modulus
> below 1/7.

Both implications are false. The first control also prevents a bound
independent of the evaluation depth for all such models. These statements
concern the entire contact lattices at the caps specified below, at every
height above an explicit constant. The larger caps floor(5M/8) contain
paid independent companions. Thus the examples do not refute a statement
restricted to the remaining collinear branch at those larger caps, the
coupled logarithmic scales, or a bound with exponent theta<1 in k.

## 1. A genuine interior pole on a complete contact line

Use the binary transition word

```text
011101001100111
```

and its M=16 coefficients c_0=1, c_(i+1)=2^(b_i)c_i. In
increasing coefficient order let

```text
P=[1,-5,0,-12,-12,-28,-16,-64],
Q=[1,-6,4,-8,4,8,0,16].
```

Direct convolution gives Q H_16-P=0 modulo z^16.
The pair has degree 7 and joint height 64. Its primitive
coprimality follows also from the companion identity below:
a common divisor would divide z^16, while P(0)=Q(0)=1.
Exact evaluation gives Q(1/8)Q(1/4)<0. Hence P/Q has
an uncancelled real pole in (1/8,1/4).

At cap L=8, any contact row (A,B) has
PB-AQ=0: the determinant has contact 16 and degree at most
7+8=15. Coprimality implies

```text
(A,B)=(a+bz)(P,Q).
```

When A,B are integral, a,b are integers by Gauss's lemma,
since Q is primitive. Therefore (P,Q) and z(P,Q) are a
complete saturated integer basis. For every H>=64,

```text
S_H=span_R{(P,Q),z(P,Q)}.
```

The pole is consequently shared by the whole nonzero evaluated
line at this cap. It is not a property of one sampled basis row
or a height cut missing another model.

For q_d=2^(floor(log_2(3^d))-2)/3^d, d>=6, Q(q_d) is
nonzero: a reduced rational root's denominator must divide
the leading coefficient 16, whereas q_d has denominator 3^d.
The irrational-rotation argument in
[[theory/g1_tower/L750_primitive_pole_certificate/_proof|L750's proof]]
shows that these q_d visit every open subinterval of (1/8,1/4)
cofinally. Thus |P(q_d)/Q(q_d)|, and also
|H_16(q_d)-P(q_d)/Q(q_d)|, are unbounded as d varies.
Here M=16 is fixed: this does not impose the target relation
M=ceil(16k/d).

Nevertheless ordinary denominator arithmetic gives, for every d,

```text
|H_16(q_d)-P(q_d)/Q(q_d)|
 <2+(256/3)3^(7d).                                  (1)
```

The right side is 2^o(k) if k=2^(d-6). A pole or even an
unbounded comparison therefore does not by itself defeat the
normalized scalar criterion. Equation (1) is an instance of
the [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/cheap_core|degree-sensitive scalar exit]].

## 2. One additional degree gives an independent paid row

For the same word put

```text
P_1=[0,1,1,2,4,4,4,8,0,-16],
Q_1=[0,1,0,0,0,-4].
```

This integer pair has degree 9, height 16 and full original
contact 16. Its exact determinant is

```text
P Q_1-P_1 Q=256 z^16.                              (2)
```

Thus the two evaluated pairs are independent for every nonzero
q. At every cap L>=9 and height H>=64 they both lie in S_H.
In particular the complete priced span at the target cap
floor(5M/8)=10 contains them. It separates every literal
yQ(q)+(1-u)P(q), for every real y and 0<u<1: the nonzero
linear functional (1-u,y) cannot annihilate two independent
evaluated vectors. This is a paid independent direction, with
no width transfer or rounding price.

There is a bounded comparison on the companion itself. Cancel
its common z only for this calculation. Its denominator is
1-4q^4>=63/64 for 0<q<=1/4, and its numerator is at most
747/512 after omitting its one negative term. It is positive,
since it is at least 1-16q^8. Hence

```text
0<P_1(q)/Q_1(q)<=83/56<2.                          (3)
```

The consumer still uses the original full-contact row (P_1,Q_1),
not a contact-shortened quotient. Its joint height, full
contact, actual error, cleared literal valuation and integer
weight membership are checked together in the retained evidence.

## 3. A pole below the entire evaluation band

A second binary word is

```text
0000100011110011111
```

with M=20. Put

```text
A=[1,-10,0,-8,8,-7,-2,56,144,34],
B=[1,-11,10,-8,16,-16,16,48,96,-128].
```

This coprime pair has degree 9, height 144 and contact 20.
Since B(1/16)B(1/8)<0, it has an uncancelled pole below
1/8, in particular below 1/7. At cap 10 the same determinant
argument shows that the entire integer contact lattice is
generated by (A,B) and z(A,B). It equals S_H in real span
for every H>=144.

The paid companion is

```text
A_1=[5,-6,0,-16,0,-11,-6,-80,64,90,72,96],
B_1=[5,-11,6,-16,16,-16,16,-80,160].
```

It has degree 11, height 160, contact 20 and

```text
A B_1-A_1 B=12288 z^20.                            (4)
```

For H>=160 it already gives direct separation at cap 11,
and thus also at the target cap floor(5M/8)=12. Furthermore,
for 0<q<=1/4, the sum of the absolute nonconstant denominator
terms is less than 7/2 and the absolute numerator sum is less
than 7. Therefore B_1(q)>3/2 and |A_1(q)/B_1(q)|<14/3<5.
This companion supplies a bounded comparison as well.

## 4. Failure analysis and successor

The failed implication tried to deduce a spectral bound from
finite binary contact and sub-half model degree alone. Exact
integer contact does not prevent a near cancellation between
a model's zero and pole. At both lower caps the pole belongs
to every affordable model, so choosing a different reduced
basis there cannot repair the assertion.

The actual larger complete spans behave differently: (2) and
(4) supply independent rows at heights 16 and 160. Those are
inside the original height budget in the retained controls,
before any inflation. Their bounds (3) and its analogue also
test direct scalar analysis. This is the explicit successor
to the failed spectral inference on these words.

For arbitrary words, the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/cheap_core|complete-core reduction]]
retains the stronger degree bound 3M/8+o(M). The examples do
not refute a spectral statement with that additional hypothesis
on the remaining full span. Nor do they prove one. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/model_gluing|overlap successor]]
instead identifies when a common finite model must continue
to an infinite binary tail, and states the exact cover and
evaluated-rank obligations still needed.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/evidence/_index|evidence contract]]
names the retained polynomial and word data and the complete
lattice, price, literal and weight checks. All results remain
author-recorded. No all-word cofinal supplier or resolution of
L527 is claimed.
