---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/coupled_clock_control
title: Coupled clocks delay the first nonbinary coefficient quadratically
desc: |
  Two coprime clocks give a proper, inexpensive rational model
  with a quadratic binary prefix. A tested unstable coupling
  either breaks the binary rule early or exceeds the degree cap.
tags: []
sources: []
created: 2026-10-21T02:28:09Z
updated: 2026-10-21T02:28:09Z
---

# Coupled clocks delay the first nonbinary coefficient quadratically

***

This author-recorded control by Plasma AI tests the finite-model
branch in the [proof map](proof_map.md). It disproves binary
continuation from any fixed linear contact multiple, even for
proper inexpensive models. It does not disprove the direct root
bound: its own denominator is stable and gives relative escape.

## Exact rational model and its complete binary prefix

Let p,q>=2 be coprime, and put

```text
t=2z^2, S_j(t)=1+t+...+t^(j-1),
A_j(t)=t^(j-1)/(1-t^j),
F(z)=(1+z)/(1-t)+z[A_p(t)+A_q(t)],
Q=(1-t)S_p(t)S_q(t),
P=(1+z)S_p(t)S_q(t)
  +z[t^(p-1)S_q(t)+t^(q-1)S_p(t)].             (1)
```

Thus F=P/Q, with

```text
deg Q=delta=2(p+q-1), deg P=delta-1,
c_(2m)=2^m,
c_(2m+1)=2^m(1+alpha_m),
alpha_m=1_(p divides m+1)+1_(q divides m+1).     (2)
```

For 0<=m<pq-1 the two indicators cannot both be one.
Each pair of transitions therefore has bits
(alpha_m,1-alpha_m), in {0,1}^2. This specifies the complete
word of length 2pq-2. At m=pq-1 both clocks ring, and

```text
c_(2pq-1)=3 c_(2pq-2).                         (3)
```

It is the first forbidden adjacent ratio. The contact prefix has
M_0=2pq-1 coefficients, not including the coefficient in (3).

There is no hidden denominator cancellation. At a nontrivial
p-th root of unity in the t variable, S_p vanishes but S_q
does not, and the numerator term z t^(p-1) S_q is nonzero.
The analogous statement holds at the nontrivial q-th roots.
At t=1 the numerator is pq+z(pq+p+q), which is nonzero
at z=1/sqrt(2) and z=-1/sqrt(2), since its proposed zero is
rational. Hence P,Q are coprime. The constant Q(0)=1 also
makes the integer pair primitive.

All denominator roots have modulus 1/sqrt(2). Its joint height
is at most (min(p,q)+2)2^(p+q-1), hence exp(O(delta)).
For p<=q the coefficients of (1-t)S_p S_q are 1 on
0<=j<p, zero on p<=j<q, and -1 on q<=j<p+q. Consequently

```text
N(Q)=2(1-2^(-p))(1+2^(-q))<2.
```

For a real evaluation point 0<xi<=1/4 one has 0<t<=1/8,
so Q(xi)>=7/8. Thus this pair passes full-interval relative
escape for every contact order at least three that it actually has.

Take p=j, q=j+1. Then

```text
delta=4j, M_0=2j(j+1)-1=delta^2/8+delta/2-1.    (4)
```

For j>=6, delta<=M_0-floor(5M_0/8)-1. The model is
therefore in the small-degree common-function range, yet does
not continue as an infinite binary model. Equation (4) makes
the required continuation length quadratic in degree in order
of magnitude. It blocks every fixed linear-threshold repair of
the [continuation bridge](binary_model_bridge.md). Its poles
remain harmless; finite binary continuation is a stronger and
false substitute for the root theorem actually needed.

## An attempted unstable coupling fails at its first return

The clocks also test a concrete coupled recurrence intended to
produce a bad pole without changing the long binary prefix.
Take consecutive p>=3, q=p+1 and replace A_p+A_q by

```text
A_p+A_q+lambda A_p A_q/(1-lambda A_p A_q).      (5)
```

The first added term is at t^(p+q-2)=t^(2p-1), with
coefficient lambda. At that position the original alpha is one:
p divides 2p and q does not. The exact binary rule forces
1+lambda in {0,1}, hence lambda in {-1,0}. This position
is strictly before the first clock collision for every p>=3.
It is a test of the actual coefficient, not just its sign.

Neither allowed value creates a pole in |z|<=1/7. The new
denominator is

```text
(1-t^p)(1-t^q)-lambda t^(p+q-2).
```

For |t|<=2/49<1/16 its difference from one has modulus
at most |t|^p+|t|^q+|t|^(p+q)+|t|^(p+q-2)<1.
The other denominators in (5) are harmless there too. Large
positive or negative feedback would make an unstable pole
possible, but already fails the first binary return. This
settles the stated scalar coupling, not every signed coupling.

Delaying the feedback until the intersection uses instead

```text
A_cap=t^(pq-1)/(1-t^(pq)),
A_p+A_q+lambda A_cap/(1-lambda A_cap).
```

For lambda nonzero its new denominator
1-t^(pq)-lambda t^(pq-1) is coprime to both clock
denominators: at any p-th or q-th root of unity its value
is -lambda t^(-1), nonzero. Its numerator is nonzero at
each new denominator root, so this entire degree-pq factor
survives in the t variable after the terms are combined.
In z its degree is 2pq=M_0+1, already beyond the contact
prefix and the permitted cap. This delayed version fails
the degree price, independently of its coefficient height.

The post-mortem is that the inexpensive long prefix comes from
the sum of two clocks. Coupling by ordinary series multiplication
responds at the sum of their delays and is checked too early;
coupling only at their intersection costs their product in degree.
A different finite-window root construction would need a different
mechanism. These controls do not establish a bad-relative binary
word or close the uniform supplier.

For the full prefix M_0 with delta<=M_0-L-1, contact
uniqueness already supplies the wider limitation: any competing
degree-at-most-L row has a determinant against (1) of degree
at most L+delta<M_0 and order at least M_0. It vanishes
identically. Thus every such row shares this same rational
function, and no changed coupling can preserve that complete
prefix while changing the available-degree model. The first-return
and degree tests above expose that existing limitation for the
two stated formulas; they do not reopen fixed-prefix perturbations.
