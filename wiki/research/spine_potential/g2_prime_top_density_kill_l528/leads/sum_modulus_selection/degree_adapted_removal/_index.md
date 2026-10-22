---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/degree_adapted_removal
title: Degree-adapted evaluation-factor removal
desc: |
  Two polynomial multipliers always cancel a rational evaluated ratio,
  with an exact least scale and correction coset. Balanced degree-filtered
  families provide the rows and a small polynomial index. Their uniform
  integral removal cost remains open.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T03:29:17Z
---

# Degree-adapted evaluation-factor removal

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/degree_adapted_removal/evidence/_index|evidence/]]: Exact least-scale and polynomial-cancellation checks, including unequal
degree allowances, a correction coset, and both outputs on the fully
rechecked qualifying r=891 source. No asymptotic selection is tested.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/degree_adapted_removal/whole_family_collision|whole_family_collision]]: Equal evaluations permit integral division by 243X-128 throughout
the bounded order family. An exact comparison shows that the resulting
interval-count upper bound cannot contradict the cube lower bound
within the forcing budget at sufficiently late balanced orders.

***

**Standing.** Author-recorded arguments and finite checks by Plasma AI.
The constructor below solves the multiplier representation problem for
supplied rows. It does not bound the primitive evaluated ratio of rows
selected from every sign source, or the height of a complete removal
path. The unbounded evaluated-independent pair, original modular
selector, weighted extension, P5 and L528 remain open.

Use the [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/c_local_removal/_index|order-pair
and evaluation-factor conventions]]

```text
F=sum a_n X^n,  a_n in {-1,1},  alpha=128/243,
C=243X-128,  s=3r+1,  D=2r,
A_s={(Q,P) in Q[X]^2: QF-P=0 modulo X^s}.
```

The height of a pair means the coefficient sup norm of its Q component;
its degree is the maximum of the two component degrees. Integral pairs
of degree below s have P determined by Q. The candidate SM1 consumer
forces every sufficiently short pair onto one rational evaluated line
under one fixed positive realizer. Two independent evaluations at
unbounded orders, with one Q-height rate below five, would contradict
that line. This alternative requires no finite-field jump or rank
condition and proves none. A delivery through the original modular
selector must separately retain its same-level jump, ranks and escape.

## The exact least evaluation scale

Let U,V be formally independent integral order-s pairs of degree at
most D. Suppose their evaluations are nonzero and proportional, with

```text
U(alpha)/V(alpha)=u/v,  gcd(u,v)=1,  u*v!=0,  v>0.
```

The ratio is common to both components and can be read in either
nonzero component. Choose nonnegative allowances k_U,k_V with

```text
deg U+k_U<=D+1,       deg V+k_V<=D+1.
```

Put

```text
K=max(k_U,k_V),
e=max(0, 5(K-k_U)-v_3(v), 5(K-k_V)-v_3(u)),
t_0=3^e,             lambda=t_0/243^K.                    (1)
```

There are integer polynomials A,B satisfying

```text
deg A<=k_U, deg B<=k_V,
A(alpha)=lambda*v,       B(alpha)=-lambda*u.              (2)
```

To prove this and its minimality, the values of integral polynomials
of degree at most k at alpha are exactly 243^(-k) Z. For sufficiency,
write the desired value as N/243^k. Descending from j=k to 1, choose
c_j in [-121,121] so that N_j-c_j*128^j is divisible by 243, and set
N_(j-1)=(N_j-c_j*128^j)/243. Coprimality of 128 and 243 gives the
unique digit. The last integer is c_0. Necessity follows by clearing
the denominator. Moreover

```text
||sum c_j X^j||_1 <= |N/243^k|+135+121k,                 (3)
```

because 121 sum_(j>=1) alpha^j=121*128/115<135 bounds the
difference between c_0 and the represented value.

For any admissible cancellation, let a=243^K A(alpha) and
b=243^K B(alpha). The relation au+bv=0 gives (a,b)=t(v,-u)
with integral t. The two degree allowances require

```text
3^[5(K-k_U)] divides tv,    3^[5(K-k_V)] divides tu.
```

Thus t must be an integer multiple of t_0, and t_0 is attainable by
(3). It is the least positive nonzero scale. The reduced denominator
of u/v need not be a power of three; allowing both multipliers removes
that restriction, with the cost in (1) retained.

## Removal, height and all admissible corrections

For A,B from (2), set

```text
J=(AU+BV)/C.                                             (4)
```

Both components are integral by Gauss's lemma. Since C(0) is nonzero,
division preserves formal order; the degree allowance gives deg J<=D.
Also

```text
det(U,J)=B det(U,V)/C.                                   (5)
```

Since B(alpha)!=0, the determinant's C multiplicity decreases
exactly one. If an entire input pair instead evaluates to zero, divide
that pair by C first. The integral quotient preserves order, lowers
degree and contracts Q-height by at least 115. This handles that case
without a ratio.

Write h_U=H(Q_U), h_V=H(Q_V), and

```text
L=lambda*(|v|h_U+|u|h_V),
T=L+(135+121k_U)h_U+(135+121k_V)h_V.
```

Every admissible cancellation whose multiplier evaluations are nonzero
satisfies

```text
h_U||A||_1+h_V||B||_1 >= L.                              (6)
```

This uses |A(alpha)|<=||A||_1, |B(alpha)|<=||B||_1 and
|t|>=t_0. The representatives (3) have the same cost at most T.
Convolution and the coefficient inequality H(CR)>=115H(R) give

```text
H(Q_J)<=T/115.                                          (7)
```

Equation (6) is a lower bound on this multiplier cost, **not** on the
height of Q_J. Cancellation in AU+BV and primitive whole-pair content
can improve the actual output.

Fix representatives A_0,B_0 from (2), and J_0 from (4). Every admissible
nontrivial cancellation has exactly the form

```text
A=ell A_0+C A_1,       B=ell B_0+C B_1,
J=ell J_0+A_1 U+B_1 V,                                 (8)
ell in Z, ell!=0,
deg A_1<=k_U-1,        deg B_1<=k_V-1.
```

A negative degree bound permits only zero. The least-scale argument
gives ell; subtracting those evaluations and using Gauss's lemma gives
A_1,B_1. Conversely every such choice is admissible. Thus (8) is the
exact integral coset problem remaining after the multiplier problem.
The ell=0 part stays in the old polynomial module and does not remove
its local index. Finding equal evaluations alone need not leave it.

## Short rows, spare degrees and small index in one family

At the balanced orders supplied by the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/c_local_removal/_index|primitive
recurrence argument]], let nu be the smaller basis degree, so
nu>=(3r-1)/2. Restrict to degree d<=D and integer height H>=1. There are
n=d+1 Q coefficients and b=s-d-1 tail equations with entries of
absolute value one. Let w be the dimension of the rational span W of
all integral solutions in that box. The cube-to-fiber argument gives

```text
w>2d-s+2-b log(d+1)/log(H+1).                            (9)
```

Indeed each image of {0,...,H}^n has at most (H+1)^w preimages:
projection onto w suitable coordinates is injective on each fiber.
There are at most (nH+1)^b images. Comparing the counts proves (9).
A single formal polynomial line meets this degree window in dimension
at most d-nu+1. Formal rank two follows if

```text
d-s+nu+1 >= b log(d+1)/log(H+1).                         (10)
```

In particular take H=2^r and, for sufficiently large r,

```text
d=ceil((3r+1)/2)+ceil(2 log_2(2r+1))<=2r.                (11)
```

The left side of (10) is at least 2 log_2(2r+1); its right side
is less than (3/2) log_2(2r+1). Thus this same family has two formal
directions and nearly r/2 spare degrees.

Let N_d be its generated Q[X]-module. Canceling dependent leading
columns produces a reduced basis. Such a basis has both
degrees at most d, since otherwise degree-d generators could not
generate its missing direction. If its determinant is a nonzero
constant times X^s tau, predictable degree gives

```text
dim(N_d intersect degree<=d)=2d-s+2-deg tau,
deg tau < b log(d+1)/log(H+1) < (3/2) log_2(2r+1).        (12)
```

Pairwise determinants of the original short generators generate the
determinant ideal, so some original pair attains its minimum C
multiplicity. Thus the row supply, degree room and logarithmic local
index are compatible statements about one family. They do not bound
the primitive ratio in (1). Nor can the spare degree be spent afresh
at every removal without accounting for intermediate degrees.

## What the actual-realizer estimate pays

Suppose the two rows already lie on the fixed line P(alpha)=beta Q(alpha)
forced by one proposed positive realizer z. Here
beta=-(27/2)(z+154/115), and the real remainder estimate gives

```text
|Q(alpha)| <= (d+1)H alpha^s/delta_z,
delta_z=(115z+136)/18>0.                                (13)
```

This follows from |F(alpha)|<=243/115 at the real place and
(1-alpha)|F(alpha)-beta|>=delta_z. No equality of real and
2-adic values of F is used.

Homogenize the two Q evaluations to degree d, call the resulting
integers z_U,z_V, and set g=gcd(z_U,z_V)>0. Nonzero evaluation on
this fixed line has a nonzero Q component. For common allowance
k=D+1-d, (1) has lambda=243^(-k), and (13) gives the explicit
sufficient bound

```text
H(Q_J) <= 2(d+1)H^2 alpha^s 243^(2d-D-1)/(115 delta_z g)
           + 2(135+121k)H/115.                          (14)
```

The first term is
2(d+1)H^2 243^(2d-s-1)/(115 delta_z g) times
128^s/243^D, the bare forcing scale. Even at 2d=s+O(log r),
using only g>=1 leaves positive height and degree losses on top
of that scale. Also 128^3>32*243^2, so that scale itself exceeds
the rate-five budget exponentially. This is failure of the generic
upper certificate, not a lower bound on any actual output. A source
estimate on g, a better joint choice, or cancellation in (8) could
still improve it.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/degree_adapted_removal/whole_family_collision|whole-family
collision test]] tries to obtain the missing saving from equal
evaluations and the 115-fold division contraction. Its resulting
counting bounds are provably compatible throughout the forcing budget
at sufficiently late balanced levels. That particular counting argument
therefore supplies no contradiction even when the fixed-realizer line
is used.

## Finite check and the remaining construction

The exact checker exercises (1)--(8) on a small coprime-ratio grid
and the retained qualifying r=891 input. For its original rows, the
canonical degree-one multipliers give a primitive 4840-bit Q-height,
above 2^(5r). After the inexpensive row change T=V-U, the allowances
are (1,445); the construction recovers A=1, B=-f automatically and
the original 1321-bit repair, with sum 2 modulo 5. The original whole
box already has independent evaluations. Neither calculation rejects
whole-family selection or proves an unbounded selector.

The remaining link is source-uniform joint row choice and integral
coset reduction, with every degree and height paid on a complete path.
For a path with current height H_j, row-change norm R_j and multipliers
A_j,B_j, a sufficient ledger is

```text
H_(j+1) <= R_j H_j max(1,(||A_j||_1+||B_j||_1)/115),
```

with any further division justified by actual common content. The sum
of these logarithmic costs must fit one fixed rate below five at the
selected unbounded levels. Polynomial factors over O(log r) steps
cost O(log^2 r) bits; linear-in-r bits at each step do not fit.
Neither (12), representation existence, nor the interval count proves
the required arithmetic estimate. No asymptotic height link is closed.
