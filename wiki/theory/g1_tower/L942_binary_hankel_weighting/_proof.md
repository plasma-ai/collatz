---
name: theory/g1_tower/L942_binary_hankel_weighting/_proof
title: Complete binary lines with large raw state norms
desc: |
  Two periodic corrections give a long binary prefix and a full
  contact line. Polynomial quotient identities exhibit an exponentially
  large raw state entry and bound every dyadically weighted entry.
tags: []
sources: []
created: 2026-10-21T20:32:53Z
updated: 2026-10-21T20:32:53Z
---

# Complete binary lines with large raw state norms

This is the author-recorded proof of
[[theory/g1_tower/L942_binary_hankel_weighting/_index|L942]],
by Plasma AI. All matrices and heights have the conventions in the
statement. The argument is elementary and uses no external theorem.

We use one finite-state fact. If a proper reduced rational series
P/Q has denominator degree s, its first s-by-s Hankel block K
is invertible. Otherwise a null vector gives a recurrence of order
below s: its first s zero terms propagate by Q's recurrence,
contradicting the reduced denominator. The shift in the basis
formed by K has characteristic polynomial X^s Q(1/X)/Q(0).
Consequently column j of K^(-1)K_N consists of the coefficients
of X^(N+j) modulo that characteristic polynomial. All coefficients
used in K_N have index at most M-1 when N=M-2s+1.

## 1. Binary contact and the full lattice

Fix an integer h>=3 and put alpha=2^(h-1), T=alpha z^h.
Write G_j(T)=1+T+...+T^(j-1), and define

```text
A_h(z)=1+z+sum_(i=2)^(h-1)2^(i-1)z^i,
Q=G_7(T)(1-T^9),
P=A_h G_7(T)G_9(T)+z[T^6 G_9(T)+T^8 G_7(T)],
s=deg Q=15h, deg P=s-1.
```

The exact series is

```text
F=P/Q=A_h/(1-T)+z[T^6/(1-T^7)+T^8/(1-T^9)].        (3)
```

For j>=0 its coefficients are

```text
f_(hj)=alpha^j,
f_(hj+1)=alpha^j[1+1_(j=6 mod 7)+1_(j=8 mod 9)],
f_(hj+i)=2^(i-1)alpha^j,  2<=i<h.                 (4)
```

The first simultaneous marked block is j=62. Before position
tau=62h+1, all transitions are binary. In an unmarked block the
first two transitions are 01; in a singly marked block they are
10; the remaining transitions, including the transition to the
next block, are 1. At tau the ratio is 3, so no infinite binary
continuation of this rational model is asserted.

Nevertheless 0<f_i<=2^i for every i, including after tau.
For i=hj+1 this follows from the displayed factor being at most
3, and from its being 1 at j=0; the other positions are immediate.
Consequently

```text
1<F(q)<1/(1-2q)<2,  0<q<1/4.                     (5)
```

The pair P,Q is coprime. At a nontrivial seventh root T,
the sole surviving term of P is zT^6 G_9(T), which is nonzero;
the ninth-root case is identical. At T=1, one has
P=63 A_h+16z and (1-2z)A_h=1-z-T. Hence a common root
there would have z=-47/32. This is impossible because
|z|=alpha^(-1/h)<1. Finally Q(0)=1. Direct coefficient
counting gives height(P,Q)<=9 alpha^15.

Let M=42h+u with 0<=u<=41. Since h>=3, one has
M<=42h+41<62h+1=tau. Choose any s<=L with L+s<M.
For c_i=f_i, i<M, every degree-L contact row (B_0,B_1)
satisfies

```text
P B_1-Q B_0=0,
```

because this polynomial is divisible by z^M and has degree
below M. Coprimality implies

```text
(B_0,B_1)=R(z)(P,Q),  deg R<=L-s.                 (6)
```

If the row is integral, R is integral: the coefficient
recursion using Q(0)=1 proves this directly. Thus the shifts
z^j(P,Q), 0<=j<=L-s, form a saturated integer basis of the
entire contact lattice. For every H>=9 alpha^15, S_H is the
full real contact space, of dimension L-s+1. Every complete
span between S_H and any S_(F H), F>=1, equals that space.
The denominator matrix of the shift basis has a unit upper
triangular first (L-s+1)-column block, hence an integer right
inverse. Its contact equations and full kernel rank follow from
(6); this is a saturated basis, not a cleared rational one.
An individual zero-evaluated row in (6) has R(q)=0; adjoining
zR(P,Q)/(Dz-x) stays on the same formal line. It cannot supply
evaluated rank two. The comparison of every nonzero evaluated
row is precisely (5).

At the coupled scales put h=floor(M/42) and
L=floor(5M/8)+Delta, where Delta>=0. Then M<tau eventually,
and

```text
3M/8-s=M/56+O(1).
```

Therefore (6) holds for every nonnegative Delta=o(M), eventually.
The model height is exp(O(M)), so H=D^floor(M/4), and any
height with log_2 H=(M/4)log_2 D+o(Md), contains its whole
shift basis eventually. The conclusion covers all S_H, every
allowed height inflation, and every such cap enlargement.
The dyadic windows have M/k tending to zero, so their binary
prefixes can occupy every sufficiently late dyadic-start window
of a single infinite binary word. Fill the intervening bits
arbitrarily. No integer Collatz realization is asserted.

## 2. The two exact state norms

For this proper model t=0 and N=M-2s+1=12h+u+1. Put

```text
chi_0(Y)=(Y^7-1)(Y^9-1)/(Y-1),
chi_h(X)=alpha^15 chi_0(X^h/alpha).
```

The polynomial chi_h is X^s Q(1/X). The identity

```text
Y^25 mod chi_0 = Y^11+Y^9+Y^7-Y^2-1              (7)
```

follows by reduction modulo Y^7-1 and Y^9-1, whose least
common multiple is chi_0. If h>27+2u, column
j=14h-u-2 of U and row h-1 have entry -alpha^25:
N+j=26h-1, and (7) gives its constant-in-Y term. Thus

```text
||U||_F >= alpha^25=2^[25(h-1)] > 4^N.             (8)
```

This holds for all sufficiently large coupled n, on the entire
complete contact-line family. In particular no fixed beta<4
can make the unweighted bound ||U||_F<=beta^N automatic there.

For completeness, every remainder Y^J modulo chi_0 has
coefficients in {-1,0,1}. It suffices to consider 0<=J<63,
since chi_0 divides Y^63-1. There is also an elementary
description. Put a=J mod 7 and b=J mod 9. Write the remainder
as Y^a+(Y^7-1)B(Y), with deg B<=7. Modulo Y^9-1 its
coefficients solve

```text
B_(j-7)-B_j=1_(j=b)-1_(j=a),  indices modulo 9,
B_8=0.
```

The step 7 visits one nine-cycle. Its solution takes at most two
adjacent integer values, one of them zero; if a!=b, B_a is the
larger value. The low-degree coefficient at a is therefore
1-B_a in {0,1}, every other low coefficient is -B_j, the
only overlapping coefficient is B_0-B_7, and the upper
coefficients are B_j. All have magnitude at most one. When
a=b the solution is B=0. This proves the asserted bound.

Write N+j=Jh+r with 0<=r<h, and let
Y^J mod chi_0=sum_i b_i Y^i. The nonzero entries in column
j of U are

```text
U_(ih+r,j)=b_i alpha^(J-i).
```

If J<15 the remainder is the monomial Y^J. Otherwise every
i<=14<J, so J-i>=0. With W=diag(2^i), each corresponding
entry of W U W^(-1), divided by 2^N, is exactly

```text
b_i 2^[-(J-i)].
```

There are at most 15 entries per column and 15h columns. Hence

```text
||W U W^(-1)||_F^2 <= 225h 4^N <= 9^N,  h>=3.     (9)
```

The last inequality follows from N>=12h+1; it holds at h=3
and its right-to-left ratio increases with h. Thus the weighted
norm bound holds with beta=3. Its use requires no claim
that the rational model continues as a binary tail. Equation
(5) provides a separate, stronger bounded-value exit.

## Verification scope

The proof's bounds are uniform in h and cover the entire integer
contact lattice. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/evidence/_index|retained exact checks]]
reconstruct small saturated bases, compare dense Hankel matrices
with the polynomial-quotient formula, test the coupled boundaries,
and check the large separating model row's full literal interface.
They are author checks, not an independent tier warrant.

The family disproves automatic control of the unweighted matrix
norm. It does not disprove a bound on the exact common scalar,
which is bounded here by (5), or the weighted norm, which satisfies
(9). The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/hankel_certificate|weighted scalar implication]]
explains this tested successor and the unresolved arbitrary-word
step. No finite check is used to infer an unbounded classification.
